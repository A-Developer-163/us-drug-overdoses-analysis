// src/routes/fatalities.ts
import { Router } from "express";
import {
  listFatalities,
  getFatalityById,
} from "../../controllers/v1/fatalities.controller";

const router = Router();

router.get("/", listFatalities);          // GET /fatalities
router.get("/:id", getFatalityById);      // GET /fatalities/:id

export default router;