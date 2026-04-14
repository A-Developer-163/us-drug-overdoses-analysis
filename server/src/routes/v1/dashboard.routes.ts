import { Router } from 'express';
import {
	getDemographics,
	getSubstances,
	getRegions
} from '../../controllers/v1/dashboard.controller';

const router = Router();

router.get('/demographics', getDemographics);
router.get('/substances', getSubstances);
router.get('/regions', getRegions);

export default router;
