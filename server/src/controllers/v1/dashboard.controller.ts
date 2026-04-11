import { Request, Response } from 'express';
import DemographicsService from '../../services/v1/demographics.service.js';
import SubstancesService from '../../services/v1/substances.service.js';

// Demographics Controllers
export const getDemographics = async (req: Request, res: Response): Promise<void> => {
	try {
		const data = await DemographicsService.getDashboardData(req.query);
		res.json({ success: true, data });
	} catch (error) {
		console.error('Error fetching demographics:', error);
		res.status(500).json({ success: false, message: 'Error fetching demographics data' });
	}
};

export const getRegions = async (req: Request, res: Response): Promise<void> => {
	try {
		const data = await DemographicsService.getRegionalData(req.query);
		res.json({ success: true, data });
	} catch (error) {
		console.error('Error fetching regional data:', error);
		res.status(500).json({ success: false, message: 'Error fetching regional data' });
	}
};

// Substances Controllers
export const getSubstances = async (req: Request, res: Response): Promise<void> => {
	try {
		const data = await SubstancesService.getDashboardData(req.query);
		res.json({ success: true, data });
	} catch (error) {
		console.error('Error fetching substances:', error);
		res.status(500).json({ success: false, message: 'Error fetching substances data' });
	}
};
