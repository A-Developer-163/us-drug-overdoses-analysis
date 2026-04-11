export interface FilterOptions {
	state_code?: string;
	year?: number;
	race_id?: number;
	sex?: string;
	start_date?: string;
	end_date?: string;
}

export interface WhereClauseResult {
	clause: string;
	values: unknown[];
}

export function buildWhereClause(filters: FilterOptions = {}): WhereClauseResult {
	const conditions: string[] = [];
	const values: unknown[] = [];

	// Helper to add a condition if the value is valid
	const addCondition = (field: string, value: unknown, table = 'df') => {
		if (value !== undefined && value !== null && value !== '') {
			conditions.push(`${table}.${field} = ?`);
			values.push(value);
		}
	};

	// State requires an explicit alias 's' (implies a JOIN on the states table)
	if (filters.state_code) {
		conditions.push(`s.state_code = ?`);
		values.push(filters.state_code);
	}

	// Year uses SQL function to extract the year from the date
	if (filters.year) {
		conditions.push(`YEAR(df.incident_date) = ?`);
		values.push(filters.year);
	}

	// Date range filtering
	if (filters.start_date) {
		conditions.push(`df.incident_date >= ?`);
		values.push(filters.start_date);
	}

	if (filters.end_date) {
		conditions.push(`df.incident_date <= ?`);
		values.push(filters.end_date);
	}

	// Direct mapping for race and sex
	addCondition('race_id', filters.race_id);
	addCondition('sex', filters.sex);

	return {
		clause: conditions.length > 0 ? `WHERE ${conditions.join(' AND ')}` : '',
		values
	};
}
