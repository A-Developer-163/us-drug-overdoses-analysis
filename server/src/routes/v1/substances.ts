// src/routes/fatalities.ts
import { Router, Request, Response } from 'express';
// Ensure you import your database pool and type definitions
import pool from '../../db'; // Adjust path as needed
import { FatalitySubstance} from '../../types'; // Adjust path as needed

const router = Router();

// GET /fatalities
router.get('/', async (req: Request, res: Response) => {
  try {
    const [rows] = await pool.query<FatalitySubstance[]>('SELECT * FROM drug_fatalities');
    
    res.json({
      success: true,
      data: rows
    });
  } catch (error) {
    console.error(error);
    res.status(500).json({ success: false, message: 'Database Error' });
  }
});

// GET /fatalities/:id
router.get('/:id', async (req: Request, res: Response) => {
  const { id } = req.params;
  try {
    const [rows] = await pool.query<FatalitySubstance[]>('SELECT * FROM drug_fatalities WHERE fatality_id = ?', [id]);

    if (rows.length === 0) {
      return res.status(404).json({ success: false, message: 'Fatality not found' });
    }

    res.json({ success: true, data: rows[0] });
  } catch (error) {
    console.error(error);
    res.status(500).json({ success: false, message: 'Database Error' });
  }
});

export default router;