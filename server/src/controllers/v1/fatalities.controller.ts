import type { Request, Response } from "express";
import FatalityService from "../../services/v1/fatalities.service";

export const listFatalities = async (
	req: Request,
	res: Response,
): Promise<void> => {
	try {
		// Parse query parameters
		const page = Math.max(1, Number(req.query.page) || 1);
		const limit = Math.min(500, Math.max(1, Number(req.query.limit) || 50));
		const sort = req.query.sort as string;
		const order = (req.query.order as string)?.toUpperCase() === "DESC" ? "DESC" : "ASC";

		// Check if pagination is requested
		const usePagination = req.query.page || req.query.limit;

		if (usePagination) {
			const result = await FatalityService.getAll({ page, limit, sort, order });
			res.json({ success: true, ...result });
		} else {
			// Legacy behavior: return all data without pagination
			const data = await FatalityService.getAll();
			res.json({ success: true, data });
		}
	} catch (error) {
		console.error(error);
		res.status(500).json({ success: false, message: "Database Error" });
	}
};

export const getFatalityById = async (
	req: Request,
	res: Response,
): Promise<void> => {
	const { id } = req.params;
	const numericId = Number(id);

	if (Number.isNaN(numericId) || numericId < 1) {
		res.status(400).json({ success: false, message: "Invalid id parameter" });
		return;
	}

	try {
		const fatality = await FatalityService.getById(numericId);

		if (!fatality) {
			res.status(404).json({ success: false, message: "Fatality not found" });
			return;
		}

		res.json({ success: true, data: fatality });
	} catch (error) {
		console.error(error);
		res.status(500).json({ success: false, message: "Database Error" });
	}
};
