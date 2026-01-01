// src/middleware/errorHandler.ts
import { Request, Response, NextFunction } from "express";

export class HttpError extends Error {
  status: number;
  constructor(status: number, message: string) {
    super(message);
    this.status = status;
    // Set the prototype explicitly (required for transpiled classes)
    Object.setPrototypeOf(this, new.target.prototype);
  }
}

/**
 * Generic error handling middleware. Must be the *last* app.use().
 */
export function errorHandler(
  err: any,
  _req: Request,
  res: Response,
  // eslint-disable-next-line @typescript-eslint/no-unused-vars
  _next: NextFunction
) {
  // If the error is a known HttpError, respect its status & message.
  if (err instanceof HttpError) {
    return res.status(err.status).json({
      success: false,
      message: err.message,
    });
  }

  // For anything else (e.g., unexpected DB errors), hide implementation detail.
  console.error('Unhandled error:', err);
  return res.status(500).json({
    success: false,
    message: 'Internal Server Error',
  });
}