-- Creating county, city, state lookup tables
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


