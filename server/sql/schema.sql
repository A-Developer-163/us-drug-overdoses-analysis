
USE accidental_drug_db;
-- -------------------------------
-- State
-- ------------------------------

CREATE TABLE IF NOT EXISTS states (
    state_id   INT UNSIGNED NOT NULL AUTO_INCREMENT,
    state_code CHAR(2)      NOT NULL,          
    PRIMARY KEY (state_id),
    UNIQUE KEY uk_states_code (state_code)
);

-- -------------------------------
-- Counties
-- ------------------------------

CREATE TABLE IF NOT EXISTS counties (
    county_id  INT UNSIGNED NOT NULL AUTO_INCREMENT,
    state_id   INT UNSIGNED NOT NULL,
    county_name VARCHAR(120) NOT NULL,
    PRIMARY KEY (county_id),
    UNIQUE KEY uk_county_state_name (state_id, county_name),
    CONSTRAINT fk_counties_state
        FOREIGN KEY (state_id) REFERENCES states (state_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);

-- -------------------------------------------------
-- Cities
-- -------------------------------------------------
CREATE TABLE IF NOT EXISTS cities (
    city_id    INT UNSIGNED NOT NULL AUTO_INCREMENT,
    county_id  INT UNSIGNED NULL,
    state_id   INT UNSIGNED NOT NULL,
    city_name  VARCHAR(120) NOT NULL,
    PRIMARY KEY (city_id),
    UNIQUE KEY uk_city_state_name (state_id, city_name),
    CONSTRAINT fk_cities_state
        FOREIGN KEY (state_id) REFERENCES states (state_id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CONSTRAINT fk_cities_county
        FOREIGN KEY (county_id) REFERENCES counties (county_id)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
    INDEX idx_cities_county (county_id)
);


--

-- Sql victim_info creation database
USE accidental_drug_db;

-- creating the schema
 
create table if not exists races
(
    race_id  INT UNSIGNED not null Auto_Increment,
    race_name VARCHAR(50) not null unique,
    PRIMARY KEY (race_id)
);

-- Ethnicity Lookup Table
create table if not exists ethnicities
(
    ethnicity_id INT UNSIGNED not null Auto_Increment,
    ethnicity_name VARCHAR(50) not null unique,
    PRIMARY KEY (ethnicity_id )
);
-- drop table if exists drug_fatalities;

Create Table if not exists drug_fatalities
(
fatality_id INT UNSIGNED not NULL AUTO_INCREMENT,
age int unsigned,
race_id int unsigned, 
ethnicity_id int unsigned,
sex Enum("Female","Male") DEFAULT null,
date_of_death date not null,
-- location VARCHAR (255) Default null,
description_of_injury TEXT,
comorbidities TEXT,
cause_of_death VARCHAR(200),
PRIMARY KEY (fatality_id),
FOREIGN KEY (race_id) REFERENCES races(race_id),
FOREIGN KEY (ethnicity_id) REFERENCES ethnicities(ethnicity_id)
);
--

create table if not exists substances (
    substance_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    substance_name VARCHAR(120) NOT NULL UNIQUE
);

create table if not exists fatality_substances (
    fatality_id int unsigned not null,
    substance_id int unsigned not null,
	
    primary key (fatality_id, substance_id),
    FOREIGN KEY (fatality_id) REFERENCES drug_fatalities(fatality_id) ON DELETE CASCADE,
    FOREIGN KEY (substance_id) REFERENCES substances(substance_id)
);

CREATE INDEX idx_fatalities_date ON drug_fatalities(date_of_death);

CREATE TABLE fatality_locations
(
    fatality_id INT UNSIGNED NOT NULL,

    -- Columns for specific attributes
    residence_city_id INT UNSIGNED,
    injury_city_id    INT UNSIGNED,
    death_city_id     INT UNSIGNED,

    PRIMARY KEY (fatality_id),
    
    CONSTRAINT fk_fatality 
        FOREIGN KEY (fatality_id) 
        REFERENCES drug_fatalities(fatality_id) 
        ON DELETE CASCADE,

    CONSTRAINT fk_res_city FOREIGN KEY (residence_city_id) REFERENCES cities(city_id),
    CONSTRAINT fk_inj_city  FOREIGN KEY (injury_city_id) REFERENCES cities(city_id),
    CONSTRAINT fk_dth_city  FOREIGN KEY (death_city_id) REFERENCES cities(city_id)
);