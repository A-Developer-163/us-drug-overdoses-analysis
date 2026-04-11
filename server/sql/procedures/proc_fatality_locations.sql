USE accidental_drug_db;

DROP PROCEDURE IF EXISTS sp_get_fatality_locations;

DELIMITER //

CREATE PROCEDURE sp_get_fatality_locations()
BEGIN
    SELECT 
        fl.fatality_id,
        c_res.city_name AS residence_city_name,
        cnt_res.county_name AS residence_county_name,
        s_res.state_code AS residence_state_code,
        c_inj.city_name AS injury_city_name,
        cnt_inj.county_name AS injury_county_name,
        s_inj.state_code AS injury_state_code,
        c_dth.city_name AS death_city_name,
        cnt_dth.county_name AS death_county_name,
        s_dth.state_code AS death_state_code
    FROM fatality_locations fl
    LEFT JOIN cities c_res ON fl.residence_city_id = c_res.city_id
    LEFT JOIN states s_res ON c_res.state_id = s_res.state_id
    LEFT JOIN counties cnt_res ON c_res.county_id = cnt_res.county_id
    LEFT JOIN cities c_inj ON fl.injury_city_id = c_inj.city_id
    LEFT JOIN states s_inj ON c_inj.state_id = s_inj.state_id
    LEFT JOIN counties cnt_inj ON c_inj.county_id = cnt_inj.county_id
    LEFT JOIN cities c_dth ON fl.death_city_id = c_dth.city_id
    LEFT JOIN states s_dth ON c_dth.state_id = s_dth.state_id
    LEFT JOIN counties cnt_dth ON c_dth.county_id = cnt_dth.county_id;
END //

DELIMITER ;