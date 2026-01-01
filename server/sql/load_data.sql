USE accidental_drug_db;
CREATE TABLE IF NOT EXISTS accidental_drug_deaths_2012_2024 (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date text,
    age SMALLINT,
    sex Enum("Female","Male") DEFAULT null,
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
    -- heroin_death_certificate_dc VARCHAR(1),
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
    morphine_not_heroin VARCHAR(1),
    xylazine VARCHAR(1),
    gabapentin VARCHAR(1),
    opiate_nos VARCHAR(1),
    heroin_morphine_codeine VARCHAR(1)
);

create table if not exists us_state_county_city (
state_code Varchar(2),
county varchar(120),
city varchar (120)
);

-- Loading in the data

show global variables like 'local_infile';
SET GLOBAL local_infile = 1;

Use accidental_drug_db;
LOAD DATA LOCAL INFILE 'E:/Programming/Uni Programming/Oct-Apr-2025 retake/DADT-midterms/server/data/cleaned_accidental_drug_related_deaths_2012-2024.csv' 
INTO TABLE accidental_drug_deaths_2012_2024
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\n',
(date, age, sex, race, ethnicity, residence_city, residence_county, residence_state, injury_city, injury_county, injury_state, injury_place, description_of_injury, death_city, death_county, death_state, cause_of_death, other_significant_conditions, heroin, cocaine, fentanyl, fentanyl_analogue, oxycodone, oxymorphone, ethanol, hydrocodone, benzodiazepine, methadone, methamphetamine, amphetamine, tramadol, hydromorphone, morphine_not_heroin, xylazine, gabapentin, opiate_nos,heroin_morphine_codeine);



LOAD DATA LOCAL INFILE 'E:\Programming\Uni Programming\Oct-Apr-2025 retake\DADT-midterms\server\data\us_state_county_city.csv',
INTO TABLE us_state_county_city,
FIELDS TERMINATED BY ',' 
LINES TERMINATED BY '\n'

show global variables like 'local_infile';
SET GLOBAL local_infile = 0;