show global variables like 'local_infile';
SET GLOBAL local_infile = 1;

Use accidental_drug_db;
LOAD DATA LOCAL INFILE 'E:/Programming/Uni Programming/Oct-Apr-2025 retake/DADT-midterms/server/data/cleaned_accidental_drug_related_deaths_2012-2024.csv' 
INTO TABLE accidental_drug_deaths_2012_2024
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(date, age, sex, race, ethnicity, residence_city, residence_county, residence_state, injury_city, injury_county, injury_state, injury_place, description_of_injury, death_city, death_county, death_state, cause_of_death, other_significant_conditions, heroin, heroin_death_certificate_dc, cocaine, fentanyl, fentanyl_analogue, oxycodone, oxymorphone, ethanol, hydrocodone, benzodiazepine, methadone, methamphetamine, amphetamine, tramadol, hydromorphone, morphine_not_heroin, xylazine, gabapentin, opiate_nos,heroin_morphine_codeine);

show global variables like 'local_infile';
SET GLOBAL local_infile = 0;