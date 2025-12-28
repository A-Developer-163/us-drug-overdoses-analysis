-- populating the state, county, city tables

-- populating the states table
insert IGNORE into states(state_code)
SELECT DISTINCT TRIM(state_code)
from us_state_county_city;


-- populating the county table
insert ignore into counties (state_id, county_name)
SELECT DISTINCT s.state_id, trim(u.county)
FROM us_state_county_city as     u
JOIN states s ON u.state_code = s.state_code;

-- populating the cities table
INSERT IGNORE INTO cities (state_id, county_id, city_name)
SELECT DISTINCT s.state_id, c.county_id, trim(u.city)
FROM us_state_county_city as u
JOIN states s ON u.state_code = s.state_code
LEFT JOIN counties c ON u.county = c.county_name AND s.state_id = c.state_id;