SELECT DISTINCT residence_city as unique_residence_city
FROM accidental_dd_cleaned;
-- results :

-- SELECT COUNT(DISTINCT residence_city) AS count_unique_residence_city
-- FROM accidental_dd_cleaned;
-- -- results : 560

SELECT DISTINCT residence_county as unique_residence_county	
FROM accidental_dd_cleaned;
-- results :

-- SELECT COUNT(DISTINCT residence_state) AS count_unique_residence_state
-- FROM accidental_dd_cleaned;
-- -- results : 36

-- SELECT COUNT(DISTINCT injury_city) AS count_unique_injury_city
-- FROM accidental_dd_cleaned;
-- -- results : 305

-- SELECT COUNT(DISTINCT injury_state) AS count_unique_injury_state
-- FROM accidental_dd_cleaned;
-- -- results : 8

-- SELECT COUNT(DISTINCT injury_place) AS count_unique_injury_place
-- FROM accidental_dd_cleaned;
-- -- results : 95

-- SELECT COUNT(DISTINCT death_city) AS count_unique_death_city
-- FROM accidental_dd_cleaned;
-- -- results : 239

-- SELECT COUNT(DISTINCT death_county) AS count_unique_death_county
-- FROM accidental_dd_cleaned;
-- -- results : 11


-- SELECT COUNT(DISTINCT death_state) AS count_unique_death_state
-- FROM accidental_dd_cleaned;
-- -- results : 3

-- SELECT COUNT(DISTINCT location) AS count_unique_location
-- FROM accidental_dd_cleaned;
-- -- results : 17

-- SELECT COUNT(DISTINCT location_if_other) AS count_unique_location_if_other
-- FROM accidental_dd_cleaned;
-- -- results : 484


-- SELECT COUNT(DISTINCT residence_city_geo) AS count_unique_residence_city_geo
-- FROM accidental_dd_cleaned;
-- -- results : 789

-- SELECT COUNT(DISTINCT injury_city_geo) AS count_unique_injury_city_geo
-- FROM accidental_dd_cleaned;
-- -- results : 618

-- SELECT COUNT(DISTINCT death_city_geo) AS count_unique_death_city_geo
-- FROM accidental_dd_cleaned;
-- -- results : 242
