// src/routes/api.ts
import { Router } from "express"
import fatalitiesRouter from "./v1/fatalities.route.ts" // Import the router you made earlier

const router = Router()

// Mount the fatalities router at the '/fatalities' path
// This combination results in: /api/fatalities
router.use("/fatalities", fatalitiesRouter)

// You can add other routers here easily, e.g.:

export default router
