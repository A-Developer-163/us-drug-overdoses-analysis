USE accidental_drug_db;

-- ---------------------------------------------------------
-- Geography Lookup Tables
-- ---------------------------------------------------------

CREATE TABLE IF NOT EXISTS states (
    state_id   INT UNSIGNED NOT NULL AUTO_INCREMENT,
    state_code CHAR(2)      NOT NULL,          
    PRIMARY KEY (state_id),
    UNIQUE KEY uk_states_code (state_code)
);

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

-- ---------------------------------------------------------
-- Demographic Lookup Tables
-- ---------------------------------------------------------

CREATE TABLE IF NOT EXISTS races (
    race_id  INT UNSIGNED NOT NULL AUTO_INCREMENT,
    race_name VARCHAR(50) NOT NULL UNIQUE,
    PRIMARY KEY (race_id)
);

CREATE TABLE IF NOT EXISTS ethnicities (
    ethnicity_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    ethnicity_name VARCHAR(50) NOT NULL UNIQUE,
    PRIMARY KEY (ethnicity_id)
);

CREATE TABLE IF NOT EXISTS substances (
    substance_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    substance_name VARCHAR(120) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS date_types (
    date_type_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    type_name    VARCHAR(50)  NOT NULL UNIQUE,
    PRIMARY KEY (date_type_id)
);

-- ---------------------------------------------------------
-- Core Fact Tables
-- ---------------------------------------------------------

CREATE TABLE IF NOT EXISTS drug_fatalities (
    fatality_id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    age INT UNSIGNED,
    race_id INT UNSIGNED, 
    ethnicity_id INT UNSIGNED,
    sex ENUM('Female', 'Male', 'Other', 'Unknown') DEFAULT NULL,
    incident_date DATE NOT NULL,
    date_type_id INT UNSIGNED NOT NULL,
    description_of_injury TEXT,
    comorbidities TEXT,
    cause_of_death VARCHAR(255),
    PRIMARY KEY (fatality_id),
    FOREIGN KEY (race_id) REFERENCES races(race_id),
    FOREIGN KEY (ethnicity_id) REFERENCES ethnicities(ethnicity_id),
    FOREIGN KEY (date_type_id) REFERENCES date_types(date_type_id), 
    INDEX idx_fatalities_date (incident_date)
);

CREATE TABLE IF NOT EXISTS fatality_substances (
    fatality_id INT UNSIGNED NOT NULL,
    substance_id INT UNSIGNED NOT NULL,
    PRIMARY KEY (fatality_id, substance_id),
    FOREIGN KEY (fatality_id) REFERENCES drug_fatalities(fatality_id) ON DELETE CASCADE,
    FOREIGN KEY (substance_id) REFERENCES substances(substance_id)
);

CREATE TABLE IF NOT EXISTS fatality_locations (
    fatality_id INT UNSIGNED NOT NULL,

    residence_city_id INT UNSIGNED,
    injury_city_id    INT UNSIGNED,
    death_city_id     INT UNSIGNED,
    
    residence_county_id INT UNSIGNED,
    injury_county_id INT UNSIGNED,
    death_county_id INT UNSIGNED,

    residence_state_id INT UNSIGNED,
    injury_state_id    INT UNSIGNED,
    death_state_id     INT UNSIGNED,

    PRIMARY KEY (fatality_id),
    
    CONSTRAINT fk_fatality_loc 
        FOREIGN KEY (fatality_id) 
        REFERENCES drug_fatalities(fatality_id) 
        ON DELETE CASCADE,

    CONSTRAINT fk_res_city FOREIGN KEY (residence_city_id) REFERENCES cities(city_id),
    CONSTRAINT fk_inj_city  FOREIGN KEY (injury_city_id) REFERENCES cities(city_id),
    CONSTRAINT fk_dth_city  FOREIGN KEY (death_city_id) REFERENCES cities(city_id),

    CONSTRAINT fk_res_county FOREIGN KEY (residence_county_id) REFERENCES counties(county_id),
    CONSTRAINT fk_inj_county FOREIGN KEY (injury_county_id) REFERENCES counties(county_id),
    CONSTRAINT fk_dth_county FOREIGN KEY (death_county_id) REFERENCES counties(county_id),

    CONSTRAINT fk_res_state FOREIGN KEY (residence_state_id) REFERENCES states(state_id),
    CONSTRAINT fk_inj_state  FOREIGN KEY (injury_state_id) REFERENCES states(state_id),
    CONSTRAINT fk_dth_state  FOREIGN KEY (death_state_id) REFERENCES states(state_id)
);