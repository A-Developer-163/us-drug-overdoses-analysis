import express from "express";
import cors from "cors";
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

app.use(express.json());
app.use("/api/v1", dataRouter);

app.listen(PORT, () => {
	console.log(`Server running on http://localhost:${PORT}`);
});
