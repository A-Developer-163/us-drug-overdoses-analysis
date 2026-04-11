import express from "express";
import dataRouter from "./routes/api.ts";

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());
app.use("/api/v1", dataRouter);

app.listen(PORT, () => {
	console.log(`Server running on http://localhost:${PORT}`);
});
