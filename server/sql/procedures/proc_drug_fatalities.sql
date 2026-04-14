USE accidental_drug_db;

DROP PROCEDURE IF EXISTS sp_get_drug_fatalities;

DELIMITER //

CREATE PROCEDURE sp_get_drug_fatalities()
BEGIN
    SELECT 
        df.fatality_id,
        df.age,
        df.sex,
        df.date_of_death,
        df.description_of_injury,
        df.comorbidities,
        df.cause_of_death,
        r.race_name,
        e.ethnicity_name
    FROM drug_fatalities df
    LEFT JOIN races r ON df.race_id = r.race_id
    LEFT JOIN ethnicities e ON df.ethnicity_id = e.ethnicity_id
    ORDER BY df.date_of_death DESC;
END //

DELIMITER ;