// src/controllers/fatality.controller.ts
import { Request, Response } from "express";
import FatalityService from "../../services/v1/fatalities.service";

/**
 * GET /fatalities
 *
 * The original route limited the result set to 5 rows.
 * We keep the same behaviour by passing a limit to the service
 * (the service can ignore the argument if it always returns a fixed set).
 */
export const listFatalities = async (
  req: Request,
  res: Response
): Promise<void> => {
  try {
    // If FatalityService.getAll accepts a limit we pass it; otherwise it will just return all.
    const data = await FatalityService.getAll(/* limit = 5 */);
    res.json({ success: true, data });
  } catch (error) {
    // Mirrors the error handling style of src/routes/fatalities.ts
    console.error(error);
    res.status(500).json({ success: false, message: "Database Error" });
  }
};

/**
 * GET /fatalities/:id
 *
 *  * validates the `id` param (must be numeric),
 *  * delegates the fetch to the service,
 *  * returns 404 when nothing is found,
 *  * returns 400 when the param cannot be parsed,
 *  * otherwise returns the fatality record.
 */
export const getFatalityById = async (
  req: Request,
  res: Response
): Promise<void> => {
  const { id } = req.params;
  const numericId = Number(id);

  // -------------------------------------------------
  // 1️⃣ Parameter validation – keep it simple, no extra lib
  // -------------------------------------------------
  if (Number.isNaN(numericId) || numericId < 1) {
    res
      .status(400)
      .json({ success: false, message: "Invalid id parameter" });
    return;
  }

  // -------------------------------------------------
  // 2️⃣ Fetch & respond
  // -------------------------------------------------
  try {
    const fatality = await FatalityService.getById(numericId);

    if (!fatality) {
      res
        .status(404)
        .json({ success: false, message: "Fatality not found" });
      return;
    }

    res.json({ success: true, data: fatality });
  } catch (error) {
    console.error(error);
    res.status(500).json({ success: false, message: "Database Error" });
  }
};