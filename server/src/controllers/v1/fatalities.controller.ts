import type { Request, Response } from "express";
import FatalityService from "../../services/v1/fatalities.service";

export const listFatalities = async (
	req: Request,
	res: Response,
): Promise<void> => {
	try {
		const data = await FatalityService.getAll();
		res.json({ success: true, data });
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
