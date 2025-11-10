use dadt_drug_deaths_db;
-- SELECT COUNT(DISTINCT date) AS count_unique_dates
-- FROM accidental_dd_cleaned;
-- -- results : 4218

-- SELECT COUNT(DISTINCT date_type) AS count_unique_date_type
-- FROM accidental_dd_cleaned;
-- -- results : 2 "Date of death" and "Date reported"

-- SELECT date_type AS count_unique_date_type
-- FROM accidental_dd_cleaned where date_type != "Date of death"
-- Limit 5 ;
-- -- results : 2

-- SELECT DISTINCT sex as unique_sex
-- FROM accidental_dd_cleaned;
-- -- results : Male, Female, Unknown ,X, NULL/Blank

-- SELECT COUNT(DISTINCT sex) AS count_unique_sex
-- FROM accidental_dd_cleaned;
-- -- results : 5

-- SELECT DISTINCT race as unique_race
-- FROM accidental_dd_cleaned;
-- -- results : White,Black or African American,Asian Indian,Other Asian (Specify),
-- Other (Specify),Asian,Asian/Indian,Unknown,Other,Other Asian,Other (Specify) Haitian,
-- Black,Other (Specify) portugese, Cape Verdean,Other (Specify) Puerto Rican,
-- Black or African American / American Indian Lenni Lenape, BLANK/NULL
-- American Indian or Alaska Native,Asian, Other,Hawaiian,Native American, Other,Chinese,Korean,Japanese

-- SELECT COUNT(DISTINCT race) AS count_unique_race
-- FROM accidental_dd_cleaned;
-- -- results : 23

-- SELECT DISTINCT ethnicity as unique_ethnicity
-- FROM accidental_dd_cleaned;
-- -- results :
-- -- No, not Spanish/Hispanic/Latino,Yes, other Spanish/Hispanic/Latino,Unknown,Yes, 
-- -- Puerto Rican,Yes, Other Spanish/Hispanic/Latino (Specify),Spanish/Hispanic/Latino,Mexican,
-- -- Mexican American, Chicano,Puerto Rican,Cuban, Yes, Mexican, Mexican American,
-- -- Chicano,Hispanic,Other Spanish/Hispanic/Latino,Not Spanish/Hispanic/Latino,Yes, Cuban,n

-- SELECT COUNT(DISTINCT ethnicity) AS count_unique_ethnicity
-- FROM accidental_dd_cleaned;
-- -- results : 16




