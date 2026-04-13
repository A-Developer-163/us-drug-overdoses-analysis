import pool from "../../db";
import type { RowDataPacket } from "mysql2";
import type { DrugFatality, PaginatedResponse } from "../../types";

interface PaginationOptions {
	page: number
	limit: number
	sort?: string
	order?: "ASC" | "DESC"
}

interface CountResult extends RowDataPacket {
	total: bigint
}

class FatalityService {
	static async getAll(options?: PaginationOptions): Promise<DrugFatality[] | PaginatedResponse<DrugFatality>> {
		// If no pagination options, return all (legacy behavior)
		if (!options) {
			const [rows] = await pool.execute<DrugFatality[]>(
				"SELECT * FROM drug_fatalities",
			);
			return rows;
		}

		const { page = 1, limit = 50, sort = "fatality_id", order = "ASC" } = options;

		// Validate inputs
		const validSortFields = ["fatality_id", "age", "sex", "race_name", "ethnicity_name"];
		const validatedSort = validSortFields.includes(sort) ? sort : "fatality_id";
		const validatedOrder = order === "DESC" ? "DESC" : "ASC";

		const offset = (page - 1) * limit;

		// Get total count
		const [countResult] = await pool.execute<CountResult[]>(
			"SELECT COUNT(*) as total FROM drug_fatalities",
		);
		const total = Number(countResult[0]?.total || 0);

		// Get paginated data
		const [rows] = await pool.execute<DrugFatality[]>(
			`SELECT * FROM drug_fatalities ORDER BY ${validatedSort} ${validatedOrder} LIMIT ? OFFSET ?`,
			[limit, offset],
		);

		const totalPages = Math.ceil(total / limit);

		return {
			data: rows,
			pagination: {
				page,
				limit,
				total,
				totalPages,
				hasNext: page < totalPages,
				hasPrev: page > 1,
			},
		};
	}

	static async getById(id: number): Promise<DrugFatality | null> {
		const [rows] = await pool.execute<DrugFatality[]>(
			"SELECT * FROM drug_fatalities WHERE fatality_id = ?",
			[id],
		);

		if (rows.length === 0) {
			return null;
		}

		return rows[0];
	}
}

export default FatalityService;
