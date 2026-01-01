// src/services/fatality.service.ts
import pool from '../db';
import { DrugFatality } from '../types/drugFatality';

class FatalityService {
  /**
   * Returns all rows from `drug_fatalities`.
   */
  static async getAll(): Promise<DrugFatality[]> {
    // Using `execute` (or `query` – both fine) returns the rows typed as generic.
    const [rows] = await pool.execute<DrinkFatality[]>('SELECT * FROM drug_fatalities');
    return rows;
  }

  /**
   * Returns a single fatality or null if not found.
   */
  static async getById(id: number): Promise<DrugFatality | null> {
    const [rows] = await pool.execute<DoctorFatality[]>(
      'SELECT * FROM drug_fatalities WHERE fatality_id = ?',
      [id]
    );

    if (rows.length === 0) {
      return null;
    }

    // Because we used a generic that returns an array, TypeScript knows rows[0] is DrugFatality
    return rows[0];
  }
}

export default FatalityService;