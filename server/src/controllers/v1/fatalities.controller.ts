import type { Request, Response } from "express"
import FatalityService from "../../services/v1/fatalities.service"
import {
	handleSuccess,
	handleServerError,
	handleClientError,
} from "../../util/response"

export const listFatalities = async (
	req: Request,
	res: Response,
): Promise<void> => {
	try {
		// Parse query parameters
		const { config } = await import("../../config")
		const page = Math.max(1, Number(req.query.page) || 1)
		const limit = Math.min(
			config.pagination.maxLimit,
			Math.max(
				config.pagination.minLimit,
				Number(req.query.limit) || config.pagination.defaultLimit,
			),
		)
		const sort = req.query.sort as string
		const order =
			(req.query.order as string)?.toUpperCase() === "DESC" ? "DESC" : "ASC"

		// Check if pagination is requested
		const usePagination = req.query.page || req.query.limit

		if (usePagination) {
			const result = await FatalityService.getAll({ page, limit, sort, order })
			handleSuccess(res, result)
		} else {
			// Legacy behavior: return all data without pagination
			const data = await FatalityService.getAll()
			handleSuccess(res, data)
		}
	} catch (error) {
		handleServerError(res, error as Error)
	}
}

export const getFatalityById = async (
	req: Request,
	res: Response,
): Promise<void> => {
	const { id } = req.params
	const numericId = Number(id)

	if (Number.isNaN(numericId) || numericId < 1) {
		handleClientError(res, 400, "Invalid id parameter")
		return
	}

	try {
		const fatality = await FatalityService.getById(numericId)

		if (!fatality) {
			handleClientError(res, 404, "Fatality not found")
			return
		}

		handleSuccess(res, fatality)
	} catch (error) {
		handleServerError(res, error as Error)
	}
}
