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


-- populating the race lookup table
insert ignore into races(race_name)
select distinct trim(race)
from accidental_drug_deaths_2012_2024;

-- populating the ethnicity lookup table
insert ignore into  ethnicities(ethnicity_name)
select distinct trim(ethnicity)
from accidental_drug_deaths_2012_2024;

-- populating the drug_fatalities lookup table
INSERT IGNORE INTO drug_fatalities (fatality_id, 
age, 
race_id, 
ethnicity_id, 
sex, 
date_of_death, 
-- location, 
description_of_injury, 
comorbidities, 
cause_of_death)

SELECT 
    d.id,
    CAST(d.age AS UNSIGNED),
    r.race_id,
    e.ethnicity_id,
    TRIM(d.sex),
    d.date, 
	-- Trim(d.location), 
	Trim(d.description_of_injury), 
	Trim(d.other_significant_conditions), 
	Trim(d.cause_of_death)
    
FROM accidental_drug_deaths_2012_2024 as d
JOIN races r ON TRIM(d.race) = r.race_name
JOIN ethnicities e ON TRIM(d.ethnicity) = e.ethnicity_name;

--

INSERT IGNORE INTO substances (substance_name)
VALUES 
    ('heroin'),
    -- ('heroin_death_certificate_dc'),
    ('cocaine'),
    ('fentanyl'),
    ('fentanyl_analogue'),
    ('oxycodone'),
    ('oxymorphone'),
    ('ethanol'),
    ('hydrocodone'),
    ('benzodiazepine'),
    ('methadone'),
    ('methamphetamine'),
    ('amphetamine'),
    ('tramadol'),
    ('hydromorphone'),
    ('morphine_non_heroin'),
    ('xylazine'),
    ('gabapentin'),
    ('opiate_nos'),
    ('heroin_morphine_codeine');
    
-- =======================================================
INSERT ignore INTO fatality_substances (fatality_id, substance_id)
SELECT 
    df.fatality_id, 
    s.substance_id
FROM accidental_drug_deaths_2012_2024 d
JOIN drug_fatalities df ON d.id = df.fatality_id
JOIN substances s ON s.substance_name IN (
    'heroin', 'cocaine', 'fentanyl', 'fentanyl analogue', 'oxycodone', 
    'oxymorphone', 'ethanol', 'hydrocodone', 'benzodiazepine', 'methadone', 
    'methamphetamine', 'amphetamine', 'tramadol', 'hydromorphone', 
    'morphine not heroin', 'xylazine', 'gabapentin', 'opiate nos', 
    'heroin morphine codeine'
)
WHERE 
    (s.substance_name = 'heroin' AND d.heroin = 'Y') OR
    (s.substance_name = 'cocaine' AND d.cocaine = 'Y') OR
    (s.substance_name = 'fentanyl' AND d.fentanyl = 'Y') OR
    (s.substance_name = 'fentanyl analogue' AND d.fentanyl_analogue = 'Y') OR
    (s.substance_name = 'oxycodone' AND d.oxycodone = 'Y') OR
    (s.substance_name = 'oxymorphone' AND d.oxymorphone = 'Y') OR
    (s.substance_name = 'ethanol' AND d.ethanol = 'Y') OR
    (s.substance_name = 'hydrocodone' AND d.hydrocodone = 'Y') OR
    (s.substance_name = 'benzodiazepine' AND d.benzodiazepine = 'Y') OR
    (s.substance_name = 'methadone' AND d.methadone = 'Y') OR
    (s.substance_name = 'methamphetamine' AND d.methamphetamine = 'Y') OR
    (s.substance_name = 'amphetamine' AND d.amphetamine = 'Y') OR
    (s.substance_name = 'tramadol' AND d.tramadol = 'Y') OR
    (s.substance_name = 'hydromorphone' AND d.hydromorphone = 'Y') OR
    (s.substance_name = 'morphine not heroin' AND d.morphine_not_heroin = 'Y') OR
    (s.substance_name = 'xylazine' AND d.xylazine = 'Y') OR
    (s.substance_name = 'gabapentin' AND d.gabapentin = 'Y') OR
    (s.substance_name = 'opiate nos' AND d.opiate_nos = 'Y') OR
    (s.substance_name = 'heroin morphine codeine' AND d.heroin_morphine_codeine = 'Y');


-- populating the fatality_locations tables

insert ignore into fatality_locations 
(
fatality_id,
residence_city_id, 
injury_city_id,  
death_city_id
)
select df.fatality_id, res.city_id, injury.city_id, death.city_id
from accidental_drug_deaths_2012_2024 as d
join drug_fatalities as df on d.id = df.fatality_id
left join  cities as res on d.residence_city = res.city_name
left join  cities as injury on d.residence_state = injury.city_name
left join  cities as death on d.residence_state = death.city_name



