import { describe, it, expect, beforeEach, vi, afterEach } from 'vitest';
import request from 'supertest';
import express, { Request, Response } from 'express';
import { listFatalities, getFatalityById } from '../../src/controllers/v1/fatalities.controller';

vi.mock('../../src/services/v1/fatalities.service', () => ({
	default: {
		getAll: vi.fn(),
		getById: vi.fn()
	}
}));

import FatalityService from '../../src/services/v1/fatalities.service';

describe('Fatalities API Endpoints', () => {
	let app: express.Application;

	const mockFatalities = [
		{ fatality_id: 1, age: 45, race_name: 'White', ethnicity_name: 'Non-Hispanic', sex: 'Male' },
		{ fatality_id: 2, age: 32, race_name: 'Black', ethnicity_name: 'Hispanic', sex: 'Female' },
		{ fatality_id: 3, age: 55, race_name: 'White', ethnicity_name: null, sex: 'Male' }
	];

	beforeEach(() => {
		app = express();
		app.use(express.json());

		app.get('/api/v1/fatalities', (req: Request, res: Response) => listFatalities(req, res));
		app.get('/api/v1/fatalities/:id', (req: Request, res: Response) => getFatalityById(req, res));
	});

	afterEach(() => {
		vi.clearAllMocks();
	});

	describe('GET /api/v1/fatalities (legacy - no pagination)', () => {
		it('should return all fatalities without pagination', async () => {
			vi.spyOn(FatalityService, 'getAll').mockResolvedValue(mockFatalities);

			const response = await request(app).get('/api/v1/fatalities');

			expect(response.status).toBe(200);
			expect(response.body).toEqual({
				success: true,
				data: mockFatalities
			});
			expect(FatalityService.getAll).toHaveBeenCalled();
		});
	});

	describe('GET /api/v1/fatalities (with pagination)', () => {
		it('should return paginated fatalities with page and limit', async () => {
			const paginatedResponse = {
				data: mockFatalities,
				pagination: {
					page: 1,
					limit: 50,
					total: 100,
					totalPages: 2,
					hasNext: true,
					hasPrev: false
				}
			};
			vi.spyOn(FatalityService, 'getAll').mockResolvedValue(paginatedResponse);

			const response = await request(app)
				.get('/api/v1/fatalities')
				.query({ page: 1, limit: 50 });

			expect(response.status).toBe(200);
			expect(response.body).toEqual({
				success: true,
				...paginatedResponse
			});
			expect(FatalityService.getAll).toHaveBeenCalledWith({
				page: 1,
				limit: 50,
				sort: undefined,
				order: 'ASC'
			});
		});

		it('should use default values when params are missing', async () => {
			const paginatedResponse = {
				data: mockFatalities,
				pagination: {
					page: 1,
					limit: 50,
					total: 50,
					totalPages: 1,
					hasNext: false,
					hasPrev: false
				}
			};
			vi.spyOn(FatalityService, 'getAll').mockResolvedValue(paginatedResponse);

			const response = await request(app)
				.get('/api/v1/fatalities')
				.query({ page: '1' });

			expect(response.status).toBe(200);
			expect(FatalityService.getAll).toHaveBeenCalledWith({
				page: 1,
				limit: 50,
				sort: undefined,
				order: 'ASC'
			});
		});

		it('should pass sort and order parameters', async () => {
			const paginatedResponse = {
				data: mockFatalities,
				pagination: {
					page: 1,
					limit: 25,
					total: 25,
					totalPages: 1,
					hasNext: false,
					hasPrev: false
				}
			};
			vi.spyOn(FatalityService, 'getAll').mockResolvedValue(paginatedResponse);

			const response = await request(app)
				.get('/api/v1/fatalities')
				.query({ page: 1, limit: 25, sort: 'age', order: 'DESC' });

			expect(response.status).toBe(200);
			expect(FatalityService.getAll).toHaveBeenCalledWith({
				page: 1,
				limit: 25,
				sort: 'age',
				order: 'DESC'
			});
		});

		it('should sanitize limit to maximum of 500', async () => {
			const paginatedResponse = {
				data: mockFatalities,
				pagination: {
					page: 1,
					limit: 500,
					total: 500,
					totalPages: 1,
					hasNext: false,
					hasPrev: false
				}
			};
			const spy = vi.spyOn(FatalityService, 'getAll').mockResolvedValue(paginatedResponse);

			await request(app)
				.get('/api/v1/fatalities')
				.query({ page: 1, limit: 1000 });

			expect(spy).toHaveBeenCalledWith(
				expect.objectContaining({
					limit: 500
				})
			);
		});

		it('should sanitize page to minimum of 1', async () => {
			const paginatedResponse = {
				data: mockFatalities,
				pagination: {
					page: 1,
					limit: 50,
					total: 50,
					totalPages: 1,
					hasNext: false,
					hasPrev: false
				}
			};
			const spy = vi.spyOn(FatalityService, 'getAll').mockResolvedValue(paginatedResponse);

			await request(app)
				.get('/api/v1/fatalities')
				.query({ page: -5, limit: 50 });

			expect(spy).toHaveBeenCalledWith(
				expect.objectContaining({
					page: 1
				})
			);
		});

		it('should return 500 on service error', async () => {
			vi.spyOn(FatalityService, 'getAll').mockRejectedValue(
				new Error('Database error')
			);

			const response = await request(app)
				.get('/api/v1/fatalities')
				.query({ page: 1, limit: 50 });

			expect(response.status).toBe(500);
			expect(response.body).toEqual({
				success: false,
				message: 'Database Error'
			});
		});
	});

	describe('GET /api/v1/fatalities/:id', () => {
		it('should return a single fatality by id', async () => {
			vi.spyOn(FatalityService, 'getById').mockResolvedValue(mockFatalities[0]);

			const response = await request(app).get('/api/v1/fatalities/1');

			expect(response.status).toBe(200);
			expect(response.body).toEqual({
				success: true,
				data: mockFatalities[0]
			});
		});

		it('should return 404 when fatality not found', async () => {
			vi.spyOn(FatalityService, 'getById').mockResolvedValue(null);

			const response = await request(app).get('/api/v1/fatalities/999');

			expect(response.status).toBe(404);
			expect(response.body).toEqual({
				success: false,
				message: 'Fatality not found'
			});
		});

		it('should return 400 for invalid id', async () => {
			const response = await request(app).get('/api/v1/fatalities/invalid');

			expect(response.status).toBe(400);
			expect(response.body).toEqual({
				success: false,
				message: 'Invalid id parameter'
			});
		});

		it('should return 400 for negative id', async () => {
			const response = await request(app).get('/api/v1/fatalities/-1');

			expect(response.status).toBe(400);
			expect(response.body).toEqual({
				success: false,
				message: 'Invalid id parameter'
			});
		});

		it('should return 500 on service error', async () => {
			vi.spyOn(FatalityService, 'getById').mockRejectedValue(
				new Error('Database error')
			);

			const response = await request(app).get('/api/v1/fatalities/1');

			expect(response.status).toBe(500);
			expect(response.body).toEqual({
				success: false,
				message: 'Database Error'
			});
		});
	});
});
