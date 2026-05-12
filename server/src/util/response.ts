import { Response } from "express"

export function handleSuccess<T>(
	res: Response,
	data: T,
	statusCode = 200,
): void {
	res.status(statusCode).json({ success: true, data })
}

export function handleServerError(
	res: Response,
	error: Error,
	message = "Database Error",
): void {
	console.error(error)
	res.status(500).json({ success: false, message })
}

export function handleClientError(
	res: Response,
	statusCode: 400 | 401 | 403 | 404,
	message: string,
): void {
	res.status(statusCode).json({ success: false, message })
}
