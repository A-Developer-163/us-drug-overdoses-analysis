import { Router } from "express";
import fatalitiesRouter from "./v1/fatalities.route";
import dashboardRouter from "./v1/dashboard.routes";

const router = Router();

router.use("/fatalities", fatalitiesRouter);
router.use("/dashboard", dashboardRouter);

export default router;
