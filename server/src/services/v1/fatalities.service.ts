import pool from "../../db";
import type { DrugFatality } from "../../types";

class FatalityService {
	static async getAll(): Promise<DrugFatality[]> {
		const [rows] = await pool.execute<DrugFatality[]>(
			"SELECT * FROM drug_fatalities",
		);
		return rows;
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
