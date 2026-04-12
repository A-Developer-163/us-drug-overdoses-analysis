import { describe, it, expect } from 'vitest';
import { buildWhereClause, FilterOptions } from '../utilis/queryBuilder';

describe('queryBuilder', () => {
	describe('buildWhereClause', () => {
		it('should return empty clause when no filters provided', () => {
			const result = buildWhereClause({});
			expect(result.clause).toBe('');
			expect(result.values).toEqual([]);
		});

		it('should build WHERE clause with state_code filter', () => {
			const result = buildWhereClause({ state_code: 'CA' });
			expect(result.clause).toBe("WHERE s.state_code = ?");
			expect(result.values).toEqual(['CA']);
		});

		it('should build WHERE clause with year filter', () => {
			const result = buildWhereClause({ year: 2023 });
			expect(result.clause).toBe("WHERE YEAR(df.incident_date) = ?");
			expect(result.values).toEqual([2023]);
		});

		it('should build WHERE clause with race_id filter', () => {
			const result = buildWhereClause({ race_id: 1 });
			expect(result.clause).toBe("WHERE df.race_id = ?");
			expect(result.values).toEqual([1]);
		});

		it('should build WHERE clause with sex filter', () => {
			const result = buildWhereClause({ sex: 'Female' });
			expect(result.clause).toBe("WHERE df.sex = ?");
			expect(result.values).toEqual(['Female']);
		});

		it('should build WHERE clause with multiple filters', () => {
			const result = buildWhereClause({ state_code: 'CA', year: 2023, sex: 'Male' });
			expect(result.clause).toBe("WHERE s.state_code = ? AND YEAR(df.incident_date) = ? AND df.sex = ?");
			expect(result.values).toEqual(['CA', 2023, 'Male']);
		});

		it('should build WHERE clause with date range filters', () => {
			const result = buildWhereClause({
				start_date: '2023-01-01',
				end_date: '2023-12-31'
			});
			expect(result.clause).toBe("WHERE df.incident_date >= ? AND df.incident_date <= ?");
			expect(result.values).toEqual(['2023-01-01', '2023-12-31']);
		});

		it('should ignore undefined and null values', () => {
			const result = buildWhereClause({
				state_code: 'CA',
				race_id: undefined,
				sex: null as unknown as string
			});
			expect(result.clause).toBe("WHERE s.state_code = ?");
			expect(result.values).toEqual(['CA']);
		});

		it('should ignore empty string values', () => {
			const result = buildWhereClause({ state_code: '', sex: 'Female' });
			expect(result.clause).toBe("WHERE df.sex = ?");
			expect(result.values).toEqual(['Female']);
		});
	});
});
