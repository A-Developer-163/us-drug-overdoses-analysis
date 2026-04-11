import pool from '../../db.js';
import { buildWhereClause, FilterOptions } from '../../utilis/queryBuilder.js';

interface MonthlyTrend {
	month: string;
	death_count: number;
}

interface SeasonalTrend {
	season: string;
	death_count: number;
}

interface AgeGroup {
	age_group: string;
	death_count: number;
}

interface PolysubstanceDemographic {
	race_name: string;
	sex: string;
	total_deaths: number;
	avg_drugs_per_fatality: number;
}

interface Comorbidity {
	comorbidity_condition: string;
	frequency: number;
}

interface StateStat {
	state_code: string;
	death_count: number;
}

interface DashboardDemographicsData {
	monthlyTrend: MonthlyTrend[];
	seasonalTrend: SeasonalTrend[];
	topAgeGroup: AgeGroup | null;
	polysubstanceDemographics: PolysubstanceDemographic[];
	topComorbidities: Comorbidity[];
	stateStats: StateStat[];
}

interface RegionalTrend {
	month: string;
	region: string;
	death_count: number;
}

interface RegionalSubstance {
	region: string;
	substance_name: string;
	count: number;
}

interface RegionalData {
	regionalTrend: RegionalTrend[];
	regionalSubstances: RegionalSubstance[];
}

class DemographicsService {
	private static _appendCondition(baseClause: string, extraCondition: string | null): string {
		if (!extraCondition) return baseClause;
		if (!baseClause) return `WHERE ${extraCondition}`;
		return `${baseClause} AND ${extraCondition}`;
	}

	// --- Dashboard Demographics ---

	static async getDashboardData(filters: FilterOptions = {}): Promise<DashboardDemographicsData> {
		const { clause, values } = buildWhereClause(filters);

		// Monthly Trend
		const sqlTrend = `
		SELECT
			DATE_FORMAT(df.incident_date, '%Y-%m-01') AS month,
			COUNT(*) AS death_count
		FROM drug_fatalities df
		LEFT JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
		LEFT JOIN states s ON fl.residence_state_id = s.state_id
		${clause}
		GROUP BY month
		ORDER BY month DESC
	`;
		const [trendRows] = await pool.execute(sqlTrend, values);

		// Seasonal Trend
		const sqlSeasonal = `
		SELECT
			CASE
				WHEN MONTH(df.incident_date) IN (12, 1, 2) THEN 'Winter'
				WHEN MONTH(df.incident_date) IN (3, 4, 5) THEN 'Spring'
				WHEN MONTH(df.incident_date) IN (6, 7, 8) THEN 'Summer'
				WHEN MONTH(df.incident_date) IN (9, 10, 11) THEN 'Fall'
			END AS season,
			COUNT(*) AS death_count
		FROM drug_fatalities df
		LEFT JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
		LEFT JOIN states s ON fl.residence_state_id = s.state_id
		${clause}
		GROUP BY season
		ORDER BY death_count DESC
	`;
		const [seasonalRows] = await pool.execute(sqlSeasonal, values);

		// Top Age Group
		const ageClause = this._appendCondition(clause, 'df.age IS NOT NULL');
		const sqlAge = `
		SELECT
			CASE
				WHEN age < 20 THEN 'Under 20'
				WHEN age BETWEEN 20 AND 29 THEN '20-29'
				WHEN age BETWEEN 30 AND 39 THEN '30-39'
				WHEN age BETWEEN 40 AND 49 THEN '40-49'
				WHEN age BETWEEN 50 AND 59 THEN '50-59'
				WHEN age >= 60 THEN '60 and over'
			END AS age_group,
			COUNT(*) AS death_count
		FROM drug_fatalities df
		LEFT JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
		LEFT JOIN states s ON fl.residence_state_id = s.state_id
		${ageClause}
		GROUP BY age_group
		ORDER BY death_count DESC
		LIMIT 1
	`;
		const [ageRows] = await pool.execute(sqlAge, values);
		const topAgeGroup = ageRows.length > 0 ? (ageRows[0] as AgeGroup) : null;

		// Polysubstance Patterns
		const polyClause = this._appendCondition(clause, 'df.race_id IS NOT NULL');
		const sqlPoly = `
		SELECT
			r.race_name,
			df.sex,
			COUNT(df.fatality_id) AS total_deaths,
			AVG(sub_drug.drug_count) AS avg_drugs_per_fatality
		FROM drug_fatalities df
		JOIN races r ON df.race_id = r.race_id
		LEFT JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
		LEFT JOIN states s ON fl.residence_state_id = s.state_id
		JOIN (
			SELECT fatality_id, COUNT(substance_id) AS drug_count
			FROM fatality_substances
			GROUP BY fatality_id
		) sub_drug ON df.fatality_id = sub_drug.fatality_id
		${polyClause}
		GROUP BY r.race_name, df.sex
		ORDER BY avg_drugs_per_fatality DESC
	`;
		const [polyRows] = await pool.execute(sqlPoly, values);

		// Top Comorbidities
		const comorbClause = this._appendCondition(
			clause,
			"comorbidities IS NOT NULL AND TRIM(comorbidities) != ''"
		);
		const sqlComorbidities = `
		SELECT
			TRIM(comorbidities) AS comorbidity_condition,
			COUNT(*) AS frequency
		FROM drug_fatalities df
		LEFT JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
		LEFT JOIN states s ON fl.residence_state_id = s.state_id
		${comorbClause}
		GROUP BY comorbidity_condition
		ORDER BY frequency DESC
		LIMIT 5
	`;
		const [comorbidityRows] = await pool.execute(sqlComorbidities, values);

		// State Stats
		const stateClause = this._appendCondition(clause, 's.state_code IS NOT NULL');
		const sqlStates = `
		SELECT
			s.state_code,
			COUNT(df.fatality_id) AS death_count
		FROM drug_fatalities df
		JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
		JOIN states s ON fl.residence_state_id = s.state_id
		${stateClause}
		GROUP BY s.state_code
		ORDER BY death_count DESC
	`;
		const [stateRows] = await pool.execute(sqlStates, values);

		return {
			monthlyTrend: trendRows as MonthlyTrend[],
			seasonalTrend: seasonalRows as SeasonalTrend[],
			topAgeGroup,
			polysubstanceDemographics: polyRows as PolysubstanceDemographic[],
			topComorbidities: comorbidityRows as Comorbidity[],
			stateStats: stateRows as StateStat[]
		};
	}

	// --- Regional Analysis ---

	static async getRegionalData(filters: FilterOptions = {}): Promise<RegionalData> {
		// Remove state filter to view all regions
		const regionFilters = { ...filters };
		delete regionFilters.state_code;

		const { clause, values } = buildWhereClause(regionFilters);
		const safeClause = this._appendCondition(clause, 's.state_code IS NOT NULL');

		// Regional Trend
		const sqlRegionTrend = `
		SELECT
			DATE_FORMAT(df.incident_date, '%Y-%m-01') AS month,
			COALESCE(
				CASE
					-- Northeast
					WHEN s.state_code IN ('CT','ME','MA','NH','RI','VT','NJ','NY','PA') THEN 'Northeast'
					-- Midwest
					WHEN s.state_code IN ('IL','IN','MI','OH','WI','IA','KS','MN','MO','NE','ND','SD') THEN 'Midwest'
					-- South
					WHEN s.state_code IN ('DE','FL','GA','MD','NC','SC','VA','DC','WV','AL','KY','MS','TN','AR','LA','OK','TX') THEN 'South'
					-- West
					WHEN s.state_code IN ('AZ','CO','ID','MT','NV','NM','UT','WY','AK','CA','HI','OR','WA') THEN 'West'
				END,
				'Unknown'
			) AS region,
			COUNT(*) AS death_count
		FROM drug_fatalities df
		JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
		LEFT JOIN states s ON fl.residence_state_id = s.state_id
		GROUP BY month, region
		ORDER BY month, region
	`;
		const [regionRows] = await pool.execute(sqlRegionTrend, values);

		// Top Substances by Region
		const sqlRegionSubstances = `
		SELECT
			COALESCE(
				CASE
					WHEN s.state_code IN ('CT','ME','MA','NH','RI','VT','NJ','NY','PA') THEN 'Northeast'
					WHEN s.state_code IN ('IL','IN','MI','OH','WI','IA','KS','MN','MO','NE','ND','SD') THEN 'Midwest'
					WHEN s.state_code IN ('DE','FL','GA','MD','NC','SC','VA','DC','WV','AL','KY','MS','TN','AR','LA','OK','TX') THEN 'South'
					WHEN s.state_code IN ('AZ','CO','ID','MT','NV','NM','UT','WY','AK','CA','HI','OR','WA') THEN 'West'
				END,
				'Unknown'
			) AS region,
			sub.substance_name,
			COUNT(*) AS count
		FROM fatality_substances fs
		JOIN substances sub ON fs.substance_id = sub.substance_id
		JOIN drug_fatalities df ON fs.fatality_id = df.fatality_id
		JOIN fatality_locations fl ON df.fatality_id = fl.fatality_id
		LEFT JOIN states s ON fl.residence_state_id = s.state_id
		${safeClause}
		GROUP BY region, sub.substance_name
		ORDER BY region, count DESC
	`;
		const [regionSubRows] = await pool.execute(sqlRegionSubstances, values);

		return {
			regionalTrend: regionRows as RegionalTrend[],
			regionalSubstances: regionSubRows as RegionalSubstance[]
		};
	}
}

export default DemographicsService;
