import express from "express";
import cors from "cors";
import rateLimit from "express-rate-limit";
import dataRouter from "./routes/api";

const app = express();
const PORT = process.env.PORT || 3000;

// CORS with permissive defaults for portfolio project
// Allows all origins in development, configurable for production
app.use(
	cors({
		origin: process.env.NODE_ENV === "production" ? process.env.FRONTEND_URL : true,
		credentials: true,
	})
);

// Rate limiting with generous limits for portfolio project
const limiter = rateLimit({
	windowMs: 15 * 60 * 1000, // 15 minutes
	max: 200, // limit each IP to 200 requests per windowMs
	message: "Too many requests from this IP, please try again later.",
	standardHeaders: true,
	legacyHeaders: false,
});
app.use("/api/", limiter);

app.use(express.json());
app.use("/api/v1", dataRouter);

app.listen(PORT, () => {
	console.log(`Server running on http://localhost:${PORT}`);
});
