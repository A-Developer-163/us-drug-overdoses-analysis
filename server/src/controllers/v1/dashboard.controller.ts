import { Request, Response } from "express"
import DemographicsService from "../../services/v1/demographics.service"
import SubstancesService from "../../services/v1/substances.service"
import { handleSuccess, handleServerError } from "../../util/response"

export const getDemographics = async (
	req: Request,
	res: Response,
): Promise<void> => {
	try {
		const data = await DemographicsService.getDashboardData(req.query)
		handleSuccess(res, data)
	} catch (error) {
		handleServerError(res, error as Error, "Error fetching demographics data")
	}
}

export const getRegions = async (
	req: Request,
	res: Response,
): Promise<void> => {
	try {
		// Remove state_code - regions span multiple states, so state filtering doesn't apply
		const { state_code, ...filters } = req.query
		const data = await DemographicsService.getRegionalData(filters)
		handleSuccess(res, data)
	} catch (error) {
		handleServerError(res, error as Error, "Error fetching regional data")
	}
}

export const getSubstances = async (
	req: Request,
	res: Response,
): Promise<void> => {
	try {
		const data = await SubstancesService.getDashboardData(req.query)
		handleSuccess(res, data)
	} catch (error) {
		handleServerError(res, error as Error, "Error fetching substances data")
	}
}
