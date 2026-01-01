// src/controllers/fatality.controller.ts
import { Request, Response, NextFunction } from 'express';
import FatalityService from '../../services/v1/fatalities.service';
import { HttpError } from '../../middleware/errorHandler'; // custom error class (see later)

class FatalityController {
  /**
   * GET /fatalities
   */
  static async list(req: Request, res: Response, next: NextFunction) {
    // No try/catch needed thanks to asyncHandler
    const data = await FatalityService.getAll();
    res.json({ success: true, data });
  }

  /**
   * GET /fatalities/:id
   */
  static async getById(req: Request, res: Response, next: NextFunction) {
    const { id } = req.params;

    // Basic param validation – you could also plug in celebrate/joi middleware
    const numericId = Number(id);
    if (Number.isNaN(numericId)) {
      throw new HttpError(400, 'Invalid id parameter');
    }

    const fatality = await FatalityService.getById(numericId);
    if (!fatality) {
      throw new HttpError(404, 'Fatality not found');
    }

    res.json({ success: true, data: fatality });
  }
}

export default FatalityController;