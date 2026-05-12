import express from "express"
import cors from "cors"
import rateLimit from "express-rate-limit"
import dataRouter from "./routes/api"
import { config } from "./config"

const app = express()
const PORT = config.server.port

// CORS with permissive defaults for portfolio project
// Allows all origins in development, configurable for production
app.use(
	cors({
		origin:
			process.env.NODE_ENV === "production" ? process.env.FRONTEND_URL : true,
		credentials: true,
	}),
)

// Rate limiting with generous limits for portfolio project
const limiter = rateLimit({
	windowMs: config.rateLimit.windowMs,
	max: config.rateLimit.max,
	message: "Too many requests from this IP, please try again later.",
	standardHeaders: true,
	legacyHeaders: false,
})
app.use("/api/", limiter)

app.use(express.json({ charset: "utf-8" }))
app.use("/api/v1", dataRouter)

app.listen(PORT, () => {
	// Server started successfully
})
