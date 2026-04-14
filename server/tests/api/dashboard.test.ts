import { describe, it, expect, beforeEach, vi, afterEach } from 'vitest';
import request from 'supertest';
import express, { Request, Response } from 'express';
import { getDemographics, getRegions, getSubstances } from '../../src/controllers/v1/dashboard.controller';

vi.mock('../../src/services/v1/demographics.service', () => ({
	default: {
		getDashboardData: vi.fn(),
		getRegionalData: vi.fn()
	}
}));

vi.mock('../../src/services/v1/substances.service', () => ({
	default: {
		getDashboardData: vi.fn()
	}
}));

import DemographicsService from '../../src/services/v1/demographics.service';
import SubstancesService from '../../src/services/v1/substances.service';

describe('Dashboard API Endpoints', () => {
	let app: express.Application;

	beforeEach(() => {
		app = express();
		app.use(express.json());

		app.get('/api/v1/dashboard/demographics', (req: Request, res: Response) =>
			getDemographics(req, res)
		);
		app.get('/api/v1/dashboard/regions', (req: Request, res: Response) => getRegions(req, res));
		app.get('/api/v1/dashboard/substances', (req: Request, res: Response) =>
			getSubstances(req, res)
		);
	});

	afterEach(() => {
		vi.clearAllMocks();
	});

	describe('GET /api/v1/dashboard/demographics', () => {
		it('should return demographics data successfully', async () => {
			const mockData = {
				monthlyTrend: [{ month: '2023-01-01', death_count: 100 }],
				seasonalTrend: [{ season: 'Winter', death_count: 150 }],
				topAgeGroup: { age_group: '40-49', death_count: 200 },
				polysubstanceDemographics: [],
				topComorbidities: [],
				stateStats: []
			};

			vi.spyOn(DemographicsService, 'getDashboardData').mockResolvedValue(mockData);

			const response = await request(app).get('/api/v1/dashboard/demographics');

			expect(response.status).toBe(200);
			expect(response.body).toEqual({ success: true, data: mockData });
			expect(DemographicsService.getDashboardData).toHaveBeenCalledWith({});
		});

		it('should pass query parameters to service', async () => {
			const mockData = { monthlyTrend: [], seasonalTrend: [], topAgeGroup: null, polysubstanceDemographics: [], topComorbidities: [], stateStats: [] };
			vi.spyOn(DemographicsService, 'getDashboardData').mockResolvedValue(mockData);

			const response = await request(app)
				.get('/api/v1/dashboard/demographics')
				.query({ state_code: 'CA', year: 2023 });

			expect(response.status).toBe(200);
			expect(DemographicsService.getDashboardData).toHaveBeenCalledWith({
				state_code: 'CA',
				year: '2023'
			});
		});

		it('should return 500 on service error', async () => {
			vi.spyOn(DemographicsService, 'getDashboardData').mockRejectedValue(
				new Error('Database error')
			);

			const response = await request(app).get('/api/v1/dashboard/demographics');

			expect(response.status).toBe(500);
			expect(response.body).toEqual({
				success: false,
				message: 'Error fetching demographics data'
			});
		});
	});

	describe('GET /api/v1/dashboard/regions', () => {
		it('should return regional data successfully', async () => {
			const mockData = {
				regionalTrend: [{ month: '2023-01-01', region: 'Northeast', death_count: 50 }],
				regionalSubstances: [{ region: 'Northeast', substance_name: 'Fentanyl', count: 100 }]
			};

			vi.spyOn(DemographicsService, 'getRegionalData').mockResolvedValue(mockData);

			const response = await request(app).get('/api/v1/dashboard/regions');

			expect(response.status).toBe(200);
			expect(response.body).toEqual({ success: true, data: mockData });
		});

		it('should remove state_code filter for regional queries', async () => {
			const mockData = { regionalTrend: [], regionalSubstances: [] };
			const spy = vi.spyOn(DemographicsService, 'getRegionalData').mockResolvedValue(mockData);

			await request(app)
				.get('/api/v1/dashboard/regions')
				.query({ state_code: 'CA', year: 2023 });

			expect(spy).toHaveBeenCalledWith({ year: '2023' });
		});

		it('should return 500 on service error', async () => {
			vi.spyOn(DemographicsService, 'getRegionalData').mockRejectedValue(
				new Error('Database error')
			);

			const response = await request(app).get('/api/v1/dashboard/regions');

			expect(response.status).toBe(500);
			expect(response.body).toEqual({
				success: false,
				message: 'Error fetching regional data'
			});
		});
	});

	describe('GET /api/v1/dashboard/substances', () => {
		it('should return substances data successfully', async () => {
			const mockData = {
				top5Substances: [
					{ substance_name: 'Fentanyl', occurrence_count: 5000 },
					{ substance_name: 'Cocaine', occurrence_count: 3000 }
				],
				commonCombinations: [
					{ drug_1: 'Fentanyl', drug_2: 'Cocaine', combination_count: 2000 }
				]
			};

			vi.spyOn(SubstancesService, 'getDashboardData').mockResolvedValue(mockData);

			const response = await request(app).get('/api/v1/dashboard/substances');

			expect(response.status).toBe(200);
			expect(response.body).toEqual({ success: true, data: mockData });
		});

		it('should pass query parameters to service', async () => {
			const mockData = { top5Substances: [], commonCombinations: [] };
			const spy = vi.spyOn(SubstancesService, 'getDashboardData').mockResolvedValue(mockData);

			await request(app)
				.get('/api/v1/dashboard/substances')
				.query({ state_code: 'NY', year: 2022 });

			expect(spy).toHaveBeenCalledWith({ state_code: 'NY', year: '2022' });
		});

		it('should return 500 on service error', async () => {
			vi.spyOn(SubstancesService, 'getDashboardData').mockRejectedValue(
				new Error('Database error')
			);

			const response = await request(app).get('/api/v1/dashboard/substances');

			expect(response.status).toBe(500);
			expect(response.body).toEqual({
				success: false,
				message: 'Error fetching substances data'
			});
		});
	});
});
