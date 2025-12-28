// src/index.ts
import express, { Request, Response } from 'express';
import pool from './db';
import { User, DrugFatality } from './types';

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());

// --- NEW ROBUST MIDDLEWARE ---
app.use((req, res, next) => {
  // Store the original res.json function
  const originalJson = res.json;

  // Override res.json to set the header first
  res.json = function (data) {
    res.setHeader('Content-Type', 'application/json; charset=utf-8');
    // Call the original function to send the actual data
    return originalJson.call(this, data);
  };

  next();
});
// -----------------------------

// Example Route: Get all fatalities
app.get('/fatalities', async (req: Request, res: Response) => {
  try {
    // The 'await' waits for the query to finish
    // We cast the result type to <User[]> to satisfy TypeScript
    const [rows] = await pool.query<DrugFatality[]>('SELECT * FROM drug_fatalities');
    
    res.json({
      success: true,
      data: rows
    });
  } catch (error) {
    console.error(error);
    res.status(500).json({ success: false, message: 'Database Error' });
  }
});

// Example Route: Get user by ID
app.get('/fatalities/:id', async (req: Request, res: Response) => {
  const { id } = req.params;
  try {
    const [rows] = await pool.query<DrugFatality[]>('SELECT * FROM drug_fatalities WHERE fatality_id = ?', [id]);

    if (rows.length === 0) {
      return res.status(404).json({ success: false, message: 'Fatality not found' });
    }

    res.json({ success: true, data: rows[0] });
  } catch (error) {
    console.error(error);
    res.status(500).json({ success: false, message: 'Database Error' });
  }
});

// Start Server
app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});