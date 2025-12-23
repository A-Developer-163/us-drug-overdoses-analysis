-- check if empty
-- SELECT COUNT(*) AS empty_date_count
-- FROM accidental_dd_cleaned
-- WHERE date IS NULL OR date = '';
-- -- result 0

-- SELECT COUNT(*) AS empty_date_type_count
-- FROM accidental_dd_cleaned
-- WHERE date_type IS NULL OR date_type = '';
-- --result 0

-- SELECT COUNT(*) AS empty_age_count
-- FROM accidental_dd_cleaned
-- WHERE age IS NULL OR age = '';
-- -- result 2

-- SELECT COUNT(*) AS empty_sex_count
-- FROM accidental_dd_cleaned
-- WHERE sex IS NULL OR sex = '';
-- result 9

-- SELECT COUNT(*) AS empty_race_count
-- FROM accidental_dd_cleaned
-- WHERE race IS NULL OR race = '';
-- -- result 66

-- SELECT COUNT(*) AS empty_ethnicity_count
-- FROM accidental_dd_cleaned
-- WHERE ethnicity IS NULL OR ethnicity = '';
-- -- result 9528

-- SELECT COUNT(*) AS empty_residence_city_count
-- FROM accidental_dd_cleaned
-- WHERE residence_city IS NULL OR residence_city = '';
-- -- result 643

-- SELECT COUNT(*) AS empty_residence_county_count
-- FROM accidental_dd_cleaned
-- WHERE residence_county IS NULL OR residence_county = '';
-- -- result 1308

-- SELECT COUNT(*) AS empty_residence_state_count
-- FROM accidental_dd_cleaned
-- WHERE residence_state IS NULL OR residence_state = '';
-- -- result 2036

-- SELECT COUNT(*) AS empty_injury_city_count
-- FROM accidental_dd_cleaned
-- WHERE injury_city IS NULL OR injury_city = '';
-- -- result 257

-- SELECT COUNT(*) AS empty_injury_county_count
-- FROM accidental_dd_cleaned
-- WHERE injury_county IS NULL OR injury_county = '';
-- -- result 3436

-- SELECT COUNT(*) AS empty_injury_place_count
-- FROM accidental_dd_cleaned
-- WHERE injury_place IS NULL OR injury_place = '';
-- -- result 390

-- SELECT COUNT(*) AS empty_description_of_injury_count
-- FROM accidental_dd_cleaned
-- WHERE description_of_injury IS NULL OR description_of_injury = '';
-- -- result 813

-- SELECT COUNT(*) AS empty_death_city_count
-- FROM accidental_dd_cleaned
-- WHERE death_city IS NULL OR death_city = '';
-- -- result 3766

-- SELECT COUNT(*) AS empty_death_county_count
-- FROM accidental_dd_cleaned
-- WHERE death_county IS NULL OR death_county = '';
-- -- result 6090

-- SELECT COUNT(*) AS empty_death_state_count
-- FROM accidental_dd_cleaned
-- WHERE death_state IS NULL OR death_state = '';
-- -- result 4873

-- SELECT COUNT(*) AS empty_location_count
-- FROM accidental_dd_cleaned
-- WHERE location IS NULL OR location = '';
-- -- result 2331

-- SELECT COUNT(*) AS empty_location_if_other_count
-- FROM accidental_dd_cleaned
-- WHERE location_if_other IS NULL OR location_if_other = '';
-- -- result 11769

-- SELECT COUNT(*) AS empty_cause_of_death_count
-- FROM accidental_dd_cleaned
-- WHERE cause_of_death IS NULL OR cause_of_death = '';
-- -- result 0

-- SELECT COUNT(*) AS empty_manner_of_death_count
-- FROM accidental_dd_cleaned
-- WHERE manner_of_death IS NULL OR manner_of_death = '';
-- -- result 9

-- SELECT COUNT(*) AS empty_other_significant_conditions_count
-- FROM accidental_dd_cleaned
-- WHERE other_significant_conditions IS NULL OR other_significant_conditions = '';
-- -- result 11614

-- SELECT COUNT(*) AS empty_heroin_count
-- FROM accidental_dd_cleaned
-- WHERE heroin IS NULL OR heroin = '';
-- -- result 9324

-- SELECT COUNT(*) AS empty_heroin_death_certificate_dc_count
-- FROM accidental_dd_cleaned
-- WHERE heroin_death_certificate_dc IS NULL OR heroin_death_certificate_dc = '';
-- -- result 12223

-- SELECT COUNT(*) AS empty_cocaine_count
-- FROM accidental_dd_cleaned
-- WHERE cocaine IS NULL OR cocaine = '';
-- -- result 7799

-- SELECT COUNT(*) AS empty_fentanyl_count
-- FROM accidental_dd_cleaned
-- WHERE fentanyl IS NULL OR fentanyl = '';
-- -- result 4152

-- SELECT COUNT(*) AS empty_fentanyl_analogue_count
-- FROM accidental_dd_cleaned
-- WHERE fentanyl_analogue IS NULL OR fentanyl_analogue = '';
-- -- result 11942

-- SELECT COUNT(*) AS empty_oxycodone_count
-- FROM accidental_dd_cleaned
-- WHERE oxycodone IS NULL OR oxycodone = '';
-- -- result 11983

-- SELECT COUNT(*) AS empty_oxymorphone_count
-- FROM accidental_dd_cleaned
-- WHERE oxymorphone IS NULL OR oxymorphone = '';
-- -- result 12788

-- SELECT COUNT(*) AS empty_ethanol_count
-- FROM accidental_dd_cleaned
-- WHERE ethanol IS NULL OR ethanol = '';
-- -- result 9630

-- SELECT COUNT(*) AS empty_hydrocodone_count
-- FROM accidental_dd_cleaned
-- WHERE hydrocodone IS NULL OR hydrocodone = '';
-- -- result 12790

-- SELECT COUNT(*) AS empty_benzodiazepine_count
-- FROM accidental_dd_cleaned
-- WHERE benzodiazepine IS NULL OR benzodiazepine = '';
-- -- result 10052

-- SELECT COUNT(*) AS empty_methadone_count
-- FROM accidental_dd_cleaned
-- WHERE methadone IS NULL OR methadone = '';
-- -- result 11772

-- SELECT COUNT(*) AS empty_meth_amphetamine_count
-- FROM accidental_dd_cleaned
-- WHERE meth_amphetamine IS NULL OR meth_amphetamine = '';
-- -- result 12836

-- SELECT COUNT(*) AS empty_amphet_count
-- FROM accidental_dd_cleaned
-- WHERE amphet IS NULL OR amphet = '';
-- -- result 12468

-- SELECT COUNT(*) AS empty_tramad_count
-- FROM accidental_dd_cleaned
-- WHERE tramad IS NULL OR tramad = '';
-- -- result 12653

-- SELECT COUNT(*) AS empty_hydromorphone_count
-- FROM accidental_dd_cleaned
-- WHERE hydromorphone IS NULL OR hydromorphone = '';
-- -- result 12883

-- SELECT COUNT(*) AS empty_morphine_not_heroin_count
-- FROM accidental_dd_cleaned
-- WHERE morphine_not_heroin IS NULL OR morphine_not_heroin = '';
-- -- result 12901

-- SELECT COUNT(*) AS empty_xylazine_count
-- FROM accidental_dd_cleaned
-- WHERE xylazine IS NULL OR xylazine = '';
-- -- result 11543

-- SELECT COUNT(*) AS empty_gabapentin_count
-- FROM accidental_dd_cleaned
-- WHERE gabapentin IS NULL OR gabapentin = '';
-- -- result 12408

-- SELECT COUNT(*) AS empty_opiate_nos_count
-- FROM accidental_dd_cleaned
-- WHERE opiate_nos IS NULL OR opiate_nos = '';
-- -- result 12835

-- SELECT COUNT(*) AS empty_heroin_morph_codeine_count
-- FROM accidental_dd_cleaned
-- WHERE heroin_morph_codeine IS NULL OR heroin_morph_codeine = '';
-- -- result 10700

-- SELECT COUNT(*) AS empty_other_opioid_count
-- FROM accidental_dd_cleaned
-- WHERE other_opioid IS NULL OR other_opioid = '';
-- -- result 12650

-- SELECT COUNT(*) AS empty_any_opioid_count
-- FROM accidental_dd_cleaned
-- WHERE any_opioid IS NULL OR any_opioid = '';
-- -- result 3171

-- SELECT COUNT(*) AS empty_other_count
-- FROM accidental_dd_cleaned
-- WHERE other IS NULL OR other = '';
-- -- result 12086

-- SELECT COUNT(*) AS empty_other_count
-- FROM accidental_dd_cleaned
-- WHERE other IS NULL OR other = '';
-- -- result 12086

-- SELECT COUNT(*) AS empty_residence_city_geo_count
-- FROM accidental_dd_cleaned
-- WHERE residence_city_geo IS NULL OR residence_city_geo = '';
-- -- result 280


-- SELECT COUNT(*) AS empty_injury_city_geo_count
-- FROM accidental_dd_cleaned
-- WHERE injury_city_geo IS NULL OR injury_city_geo = '';
-- -- result 168

-- SELECT COUNT(*) AS empty_death_city_geo_count
-- FROM accidental_dd_cleaned
-- WHERE death_city_geo IS NULL OR death_city_geo = '';
-- -- result 1