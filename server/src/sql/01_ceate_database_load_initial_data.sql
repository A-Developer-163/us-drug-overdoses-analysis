-- ============================================================
-- DATABASE INITIALIZATION
-- ============================================================

DROP DATABASE IF EXISTS accidental_drug_db;
CREATE DATABASE accidental_drug_db;
USE accidental_drug_db;

-- ============================================================
-- TABLE CREATION
-- ============================================================

-- Main table for accidental drug death records
CREATE TABLE IF NOT EXISTS accidental_drug_deaths_2012_2024 (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE,
    date_type VARCHAR(50),
    age SMALLINT,
    sex Enum("Female","Male") DEFAULT NULL,
    race VARCHAR(50),
    ethnicity VARCHAR(50),
    residence_city VARCHAR(100),
    residence_county VARCHAR(100),
    residence_state CHAR(2),
    injury_city VARCHAR(100),
    injury_county VARCHAR(100),
    injury_state CHAR(2),
    injury_place VARCHAR(255),
    description_of_injury TEXT,
    death_city VARCHAR(100),
    death_county VARCHAR(100),
    death_state CHAR(2),
    cause_of_death VARCHAR(255),
    other_significant_conditions TEXT,
    heroin VARCHAR(1),
    cocaine VARCHAR(1),
    fentanyl VARCHAR(1),
    fentanyl_analogue VARCHAR(1),
    oxycodone VARCHAR(1),
    oxymorphone VARCHAR(1),
    ethanol VARCHAR(1),
    hydrocodone VARCHAR(1),
    benzodiazepine VARCHAR(1),
    methadone VARCHAR(1),
    methamphetamine VARCHAR(1),
    amphetamine VARCHAR(1),
    tramadol VARCHAR(1),
    hydromorphone VARCHAR(1),
    xylazine VARCHAR(1),
    gabapentin VARCHAR(1),
    opiate_nos VARCHAR(1),
    -- Additional substances
    sub_2_a VARCHAR(1),
    sub_4_anpp VARCHAR(1),
    sub_6_mam VARCHAR(1),
    bath_salts VARCHAR(1),
    bromazolam VARCHAR(1),
    buprenorphine VARCHAR(1),
    bupropion VARCHAR(1),
    butalbital VARCHAR(1),
    cathinone VARCHAR(1),
    chlorpheniramine VARCHAR(1),
    clozapine VARCHAR(1),
    codeine VARCHAR(1),
    difluoroethane VARCHAR(1),
    diphenhydramine VARCHAR(1),
    doxycycline VARCHAR(1),
    etonitazene VARCHAR(1),
    ghb VARCHAR(1),
    hexadrone VARCHAR(1),
    ketamine VARCHAR(1),
    lsd VARCHAR(1),
    loperamide VARCHAR(1),
    mdma VARCHAR(1),
    meperidine VARCHAR(1),
    methoxyphencyclidine VARCHAR(1),
    metonitazene VARCHAR(1),
    mitragynine VARCHAR(1),
    morphine VARCHAR(1),
    n_ethyl_pentylone VARCHAR(1),
    opiate VARCHAR(1),
    opioid VARCHAR(1),
    other VARCHAR(1),
    paroxetine VARCHAR(1),
    phenobarbital VARCHAR(1),
    phencyclidine VARCHAR(1),
    propofol VARCHAR(1),
    pseudoephedrine VARCHAR(1),
    protonitazene VARCHAR(1),
    quetiapine VARCHAR(1),
    sertraline VARCHAR(1),
    tapentadol VARCHAR(1),
    topiramate VARCHAR(1),
    u_47700 VARCHAR(1),
    zolpidem VARCHAR(1)
);

-- Reference table for state, county, and city data
CREATE TABLE IF NOT EXISTS us_state_county_city (
    state_code VARCHAR(2),
    county VARCHAR(120),
    city VARCHAR(120)
);

-- ============================================================
-- DATA IMPORT
-- ============================================================

SET GLOBAL local_infile = 1;


LOAD DATA LOCAL INFILE 'C:/project/data/cleaned_accidental_drug_related_deaths_2012-2024.csv'
INTO TABLE accidental_drug_deaths_2012_2024
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 LINES
(
    date, date_type, age, sex, race, ethnicity, 
    residence_city, residence_county, residence_state, 
    injury_city, injury_county, injury_state, injury_place, 
    description_of_injury, death_city, death_county, death_state, 
    cause_of_death, other_significant_conditions, 
    heroin, cocaine, fentanyl, fentanyl_analogue, oxycodone, oxymorphone, ethanol, 
    hydrocodone, benzodiazepine, methadone, methamphetamine, amphetamine, tramadol, 
    hydromorphone, xylazine, gabapentin, opiate_nos, 
    sub_2_a, sub_4_anpp, sub_6_mam, bath_salts, bromazolam, buprenorphine, bupropion, butalbital, 
    cathinone, chlorpheniramine, clozapine, codeine, difluoroethane, diphenhydramine, doxycycline, 
    etonitazene, ghb, hexadrone, ketamine, lsd, loperamide, mdma, meperidine, methoxyphencyclidine, 
    metonitazene, mitragynine, morphine, n_ethyl_pentylone, opiate, opioid, other, paroxetine, 
    phenobarbital, phencyclidine, propofol, pseudoephedrine, protonitazene, quetiapine, 
    sertraline, tapentadol, topiramate, u_47700, zolpidem
);

-- Import location reference data
LOAD DATA LOCAL INFILE 'data/State,_County_and_City_FIPS_Reference_Table_20260419.csv'
INTO TABLE us_state_county_city
FIELDS TERMINATED BY ',' ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(@state_name, @county_name, @city_name, @state_code, @state_fips, @county_code, @stcnty_fips, @city_code, @stcntycity_fips)
SET county = @county_name, city = @city_name, state_code = @state_code;

-- ============================================================
-- DATA CLEANING & NORMALIZATION
-- ============================================================

SET SQL_SAFE_UPDATES = 0;

UPDATE accidental_drug_deaths_2012_2024
SET 
    residence_state = IF(residence_state IN ('nu', 'null', 'NULL'), NULL, residence_state),
    residence_city = IF(residence_city IN ('null', 'NULL'), NULL, residence_city),
    injury_state = IF(injury_state IN ('nu', 'null'), NULL, injury_state),
    injury_city = IF(injury_city IN ('null'), NULL, injury_city),
    death_state = IF(death_state IN ('nu', 'null'), NULL, death_state),
    death_city = IF(death_city IN ('null'), NULL, death_city),
    race = IF(race IN ('null'), NULL, race),
    ethnicity = IF(ethnicity IN ('null'), NULL, ethnicity),
    description_of_injury = IF(description_of_injury IN ('null'), NULL, description_of_injury),
    cause_of_death = IF(cause_of_death IN ('null'), NULL, cause_of_death),
    other_significant_conditions = IF(other_significant_conditions IN ('null'), NULL, other_significant_conditions);

SET SQL_SAFE_UPDATES = 1;

SET GLOBAL local_infile = 0;