-- 1. Optimize Substance lookups (Reverse lookup)
-- Allows fast filtering: "Show all deaths involving substance X"
CREATE INDEX idx_fat_substance_substance 
ON fatality_substances (substance_id);

-- 2. Optimize Demographic filtering
-- Allows fast grouping/filtering by Race, Sex, and Age
CREATE INDEX idx_fatalities_race 
ON drug_fatalities (race_id);

CREATE INDEX idx_fatalities_sex 
ON drug_fatalities (sex);

CREATE INDEX idx_fatalities_age 
ON drug_fatalities (age);

-- 3. Optimize Geographic filtering
-- Essential for generating Map visualizations
-- Indexing Injury Location (most critical for event mapping)
CREATE INDEX idx_fat_loc_inj_county 
ON fatality_locations (injury_county_id);

CREATE INDEX idx_fat_loc_inj_city 
ON fatality_locations (injury_city_id);

-- Indexing Death Location
CREATE INDEX idx_fat_loc_dth_county 
ON fatality_locations (death_county_id);

CREATE INDEX idx_fat_loc_dth_city 
ON fatality_locations (death_city_id);

-- Indexing Residence Location
CREATE INDEX idx_fat_loc_res_county 
ON fatality_locations (residence_county_id);

CREATE INDEX idx_fat_loc_res_city 
ON fatality_locations (residence_city_id);