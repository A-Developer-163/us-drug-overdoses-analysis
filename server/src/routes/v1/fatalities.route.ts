import { Router } from "express";
import {
	listFatalities,
	getFatalityById,
} from "../../controllers/v1/fatalities.controller";

const router = Router();

router.get("/", listFatalities);
router.get("/:id", getFatalityById);

export default router;
