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