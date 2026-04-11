import pool from '../../db.js';
	import { buildWhereClause, FilterOptions } from '../../utilis/queryBuilder.js';

	interface Top5Substance {
		substance_name: string;
		occurrence_count: number;
	}

	interface SubstanceCombination {
		drug_1: string;
		drug_2: string;
		combination_count: number;
	}

	interface DashboardData {
		top5Substances: Top5Substance[];
		commonCombinations: SubstanceCombination[];
	}

	class SubstancesService {
		static async getDashboardData(filters: FilterOptions = {}): Promise<DashboardData> {
			// Build dynamic WHERE clause for filtering
			const { clause, values } = buildWhereClause(filters);

			// Fetch Top 5 Substances
			const sqlTop5 = `
			SELECT
				sub.substance_name,
				COUNT(fs.fatality_id) AS occurrence_count
			FROM substances sub
			JOIN fatality_substances fs ON sub.substance_id = fs.substance_id
			JOIN drug_fatalities df ON fs.fatality_id = df.fatality_id
			LEFT JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
			LEFT JOIN cities c ON fl.death_city_id = c.city_id
			LEFT JOIN states s_loc ON c.state_id = s_loc.state_id
			${clause}
			GROUP BY sub.substance_name
			ORDER BY occurrence_count DESC
			LIMIT 5
		`;
			const [top5Rows] = await pool.execute(sqlTop5, values);

			// Fetch Most Common Combinations
			const sqlCombinations = `
			SELECT
				s1.substance_name AS drug_1,
				s2.substance_name AS drug_2,
				COUNT(*) AS combination_count
			FROM fatality_substances fs1
			JOIN fatality_substances fs2
				ON fs1.fatality_id = fs2.fatality_id
				AND fs1.substance_id < fs2.substance_id
			JOIN substances s1 ON fs1.substance_id = s1.substance_id
			JOIN substances s2 ON fs2.substance_id = s2.substance_id
			JOIN drug_fatalities df ON fs1.fatality_id = df.fatality_id
			LEFT JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
			LEFT JOIN cities c ON fl.death_city_id = c.city_id
			LEFT JOIN states s_loc ON c.state_id = s_loc.state_id
			${clause}
			GROUP BY s1.substance_name, s2.substance_name
			ORDER BY combination_count DESC
			LIMIT 10
		`;
			const [combinationsRows] = await pool.execute(sqlCombinations, values);

			return {
				top5Substances: top5Rows as Top5Substance[],
				commonCombinations: combinationsRows as SubstanceCombination[],
			};
		}
	}

	export default SubstancesService;
