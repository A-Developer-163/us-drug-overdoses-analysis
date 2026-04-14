-- ============================================================
-- TABLE INDEX OPTIMISATION
-- ============================================================

-- ============================================================
-- SUBSTANCE LOOKUPS INDEXES
-- ============================================================

CREATE INDEX idx_fat_substance_substance 
ON fatality_substances (substance_id);

-- ============================================================
-- DEMOGRAPHIC FILTERING IDEXES
-- ============================================================

CREATE INDEX idx_fatalities_race 
ON drug_fatalities (race_id);

CREATE INDEX idx_fatalities_sex 
ON drug_fatalities (sex);

CREATE INDEX idx_fatalities_age 
ON drug_fatalities (age);

-- ============================================================
--  GEOGRAPHIC FILTERING INDEXES
-- ============================================================

CREATE INDEX idx_fat_loc_inj_county 
ON fatality_locations (injury_county_id);

CREATE INDEX idx_fat_loc_inj_city 
ON fatality_locations (injury_city_id);


CREATE INDEX idx_fat_loc_dth_county 
ON fatality_locations (death_county_id);

CREATE INDEX idx_fat_loc_dth_city 
ON fatality_locations (death_city_id);


CREATE INDEX idx_fat_loc_res_county 
ON fatality_locations (residence_county_id);

CREATE INDEX idx_fat_loc_res_city 
ON fatality_locations (residence_city_id);