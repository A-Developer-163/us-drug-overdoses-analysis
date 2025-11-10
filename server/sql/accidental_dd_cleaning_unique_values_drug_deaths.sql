use dadt_drug_deaths_db;
-- SELECT DISTINCT cause_of_death as unique_cause_of_death
-- FROM accidental_dd_cleaned;


-- SELECT COUNT(DISTINCT cause_of_death) AS count_unique_cause_of_death
-- FROM accidental_dd_cleaned;
-- -- results : 7600


-- SELECT DISTINCT manner_of_death as unique_manner_of_death
-- FROM accidental_dd_cleaned;
-- -- results : 'Accident', 'Acciddent','Pending','','Natural'

-- SELECT COUNT(DISTINCT manner_of_death) AS count_unique_manner_of_death
-- FROM accidental_dd_cleaned;
-- -- results : 5

-- SELECT COUNT(DISTINCT other_significant_conditions) AS count_unique_other_significant_conditions
-- FROM accidental_dd_cleaned;
-- -- results : 382

SELECT DISTINCT heroin_death_certificate_dc as unique_heroin_death_certificate_dc
FROM accidental_dd_cleaned;
-- results : '', 'Y'

