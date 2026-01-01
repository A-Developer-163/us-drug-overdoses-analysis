// src/index.ts
import express, { Request, Response } from 'express';
import cors from 'cors';
import path from 'path';
import pool from './db';
import { DrugFatality } from './types';
import dataRouter from './routes/api';

const app = express();
const PORT = process.env.PORT || 3000;

// Path to svelte build
// const DIST_PATH = path.join(__dirname, '../../client/public');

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
// ----------Routes-------------------

app.use('/api/v1', dataRouter);

// Example Route: Get all fatalities



// Start Server
app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});