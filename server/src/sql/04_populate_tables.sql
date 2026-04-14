-- ================================================================================
-- ETL SCRIPT: POPULATE DRUG FATALITIES DATA WAREHOUSE
-- Purpose: Transforms raw data into a normalized schema (dimensions, facts, etc.)
-- ================================================================================

-- --------------------------------------------------------------------------------
-- 1. POPULATE LOCATION DIMENSIONS (STATES, COUNTIES, CITIES)
-- --------------------------------------------------------------------------------

INSERT IGNORE INTO states (state_code)
SELECT DISTINCT TRIM(state_code) 
FROM us_state_county_city;

INSERT IGNORE INTO counties (state_id, county_name)
SELECT DISTINCT 
    s.state_id, 
    TRIM(u.county) AS county_name
FROM us_state_county_city AS u
JOIN states s ON u.state_code = s.state_code;

INSERT IGNORE INTO cities (state_id, county_id, city_name)
SELECT DISTINCT 
    s.state_id, 
    c.county_id, 
    TRIM(u.city) AS city_name
FROM us_state_county_city AS u
JOIN states s ON u.state_code = s.state_code
LEFT JOIN counties c ON u.county = c.county_name AND s.state_id = c.state_id;

-- --------------------------------------------------------------------------------
-- 2. POPULATE DEMOGRAPHIC & DATE DIMENSIONS
-- --------------------------------------------------------------------------------

INSERT IGNORE INTO races (race_name)
SELECT DISTINCT TRIM(race) FROM accidental_drug_deaths_2012_2024;

INSERT IGNORE INTO ethnicities (ethnicity_name)
SELECT DISTINCT TRIM(ethnicity) FROM accidental_drug_deaths_2012_2024;

INSERT IGNORE INTO date_types (type_name)
SELECT DISTINCT TRIM(date_type)
FROM accidental_drug_deaths_2012_2024
WHERE date_type IS NOT NULL AND TRIM(date_type) != '';

-- --------------------------------------------------------------------------------
-- 3. POPULATE MAIN FACT TABLE (DRUG_FATALITIES)
-- --------------------------------------------------------------------------------

INSERT IGNORE INTO drug_fatalities (
    fatality_id, 
    age, 
    race_id, 
    ethnicity_id, 
    sex, 
    incident_date,
    date_type_id,
    description_of_injury, 
    comorbidities, 
    cause_of_death
)
SELECT 
    d.id,
    d.age,
    r.race_id,
    e.ethnicity_id,
    TRIM(d.sex),
    d.date,
    dt.date_type_id,
    TRIM(d.description_of_injury), 
    TRIM(d.other_significant_conditions), 
    TRIM(d.cause_of_death)
FROM accidental_drug_deaths_2012_2024 AS d
LEFT JOIN races r ON TRIM(d.race) = r.race_name
LEFT JOIN ethnicities e ON TRIM(d.ethnicity) = e.ethnicity_name
LEFT JOIN date_types dt ON TRIM(d.date_type) = dt.type_name;

-- --------------------------------------------------------------------------------
-- 4. POPULATE SUBSTANCES LOOKUP TABLE
-- --------------------------------------------------------------------------------

INSERT IGNORE INTO substances (substance_name)
VALUES 
    ('2-a'), ('4-anpp'), ('6-mam'), ('amphetamine'), ('bath salts'),
    ('benzodiazepine'), ('bromazolam'), ('buprenorphine'), ('bupropion'),
    ('butalbital'), ('cathinone'), ('chlorpheniramine'), ('clozapine'),
    ('cocaine'), ('codeine'), ('difluoroethane'), ('diphenhydramine'),
    ('doxycycline'), ('ethanol'), ('etonitazene'), ('fentanyl'),
    ('fentanyl_analogue'), ('gabapentin'), ('ghb'), ('hexadrone'),
    ('heroin'), ('hydrocodone'), ('hydromorphone'), ('ketamine'), ('lsd'),
    ('loperamide'), ('mdma'), ('meperidine'), ('methadone'),
    ('methamphetamine'), ('methoxyphencyclidine'), ('metonitazene'),
    ('mitragynine'), ('morphine'), ('morphine_not_heroin'),
    ('n-ethyl-pentylone'), ('opiate'), ('opiate_nos'), ('opioid'),
    ('other'), ('oxycodone'), ('oxymorphone'), ('paroxetine'),
    ('phenobarbital'), ('phencyclidine'), ('propofol'), ('pseudoephedrine'),
    ('protonitazene'), ('quetiapine'), ('sertraline'), ('tapentadol'),
    ('topiramate'), ('tramadol'), ('u-47700'), ('xylazine'), ('zolpidem');

-- --------------------------------------------------------------------------------
-- 5. POPULATE JUNCTION TABLE (FATALITY_SUBSTANCES)
-- --------------------------------------------------------------------------------

-- Maps substance columns (Y/N flags) to the substance lookup table
INSERT IGNORE INTO fatality_substances (fatality_id, substance_id)
SELECT 
    df.fatality_id, 
    s.substance_id
FROM accidental_drug_deaths_2012_2024 d
JOIN drug_fatalities df ON d.id = df.fatality_id
JOIN substances s ON 1=1
WHERE 
    (s.substance_name = '2-a' AND d.sub_2_a = 'Y') OR
    (s.substance_name = '4-anpp' AND d.sub_4_anpp = 'Y') OR
    (s.substance_name = '6-mam' AND d.sub_6_mam = 'Y') OR
    (s.substance_name = 'amphetamine' AND d.amphetamine = 'Y') OR
    (s.substance_name = 'bath salts' AND d.bath_salts = 'Y') OR
    (s.substance_name = 'benzodiazepine' AND d.benzodiazepine = 'Y') OR
    (s.substance_name = 'bromazolam' AND d.bromazolam = 'Y') OR
    (s.substance_name = 'buprenorphine' AND d.buprenorphine = 'Y') OR
    (s.substance_name = 'bupropion' AND d.bupropion = 'Y') OR
    (s.substance_name = 'butalbital' AND d.butalbital = 'Y') OR
    (s.substance_name = 'cathinone' AND d.cathinone = 'Y') OR
    (s.substance_name = 'chlorpheniramine' AND d.chlorpheniramine = 'Y') OR
    (s.substance_name = 'clozapine' AND d.clozapine = 'Y') OR
    (s.substance_name = 'cocaine' AND d.cocaine = 'Y') OR
    (s.substance_name = 'codeine' AND d.codeine = 'Y') OR
    (s.substance_name = 'difluoroethane' AND d.difluoroethane = 'Y') OR
    (s.substance_name = 'diphenhydramine' AND d.diphenhydramine = 'Y') OR
    (s.substance_name = 'doxycycline' AND d.doxycycline = 'Y') OR
    (s.substance_name = 'ethanol' AND d.ethanol = 'Y') OR
    (s.substance_name = 'etonitazene' AND d.etonitazene = 'Y') OR
    (s.substance_name = 'fentanyl' AND d.fentanyl = 'Y') OR
    (s.substance_name = 'fentanyl_analogue' AND d.fentanyl_analogue = 'Y') OR
    (s.substance_name = 'gabapentin' AND d.gabapentin = 'Y') OR
    (s.substance_name = 'ghb' AND d.ghb = 'Y') OR
    (s.substance_name = 'hexadrone' AND d.hexadrone = 'Y') OR
    (s.substance_name = 'heroin' AND d.heroin = 'Y') OR
    (s.substance_name = 'hydrocodone' AND d.hydrocodone = 'Y') OR
    (s.substance_name = 'hydromorphone' AND d.hydromorphone = 'Y') OR
    (s.substance_name = 'ketamine' AND d.ketamine = 'Y') OR
    (s.substance_name = 'lsd' AND d.lsd = 'Y') OR
    (s.substance_name = 'loperamide' AND d.loperamide = 'Y') OR
    (s.substance_name = 'mdma' AND d.mdma = 'Y') OR
    (s.substance_name = 'meperidine' AND d.meperidine = 'Y') OR
    (s.substance_name = 'methadone' AND d.methadone = 'Y') OR
    (s.substance_name = 'methamphetamine' AND d.methamphetamine = 'Y') OR
    (s.substance_name = 'methoxyphencyclidine' AND d.methoxyphencyclidine = 'Y') OR
    (s.substance_name = 'metonitazene' AND d.metonitazene = 'Y') OR
    (s.substance_name = 'mitragynine' AND d.mitragynine = 'Y') OR
    (s.substance_name = 'morphine' AND d.morphine = 'Y') OR
    (s.substance_name = 'morphine_not_heroin' AND d.morphine_not_heroin = 'Y') OR
    (s.substance_name = 'n-ethyl-pentylone' AND d.n_ethyl_pentylone = 'Y') OR
    (s.substance_name = 'opiate' AND d.opiate = 'Y') OR
    (s.substance_name = 'opiate_nos' AND d.opiate_nos = 'Y') OR
    (s.substance_name = 'opioid' AND d.opioid = 'Y') OR
    (s.substance_name = 'other' AND d.other = 'Y') OR
    (s.substance_name = 'oxycodone' AND d.oxycodone = 'Y') OR
    (s.substance_name = 'oxymorphone' AND d.oxymorphone = 'Y') OR
    (s.substance_name = 'paroxetine' AND d.paroxetine = 'Y') OR
    (s.substance_name = 'phencyclidine' AND d.phencyclidine = 'Y') OR
    (s.substance_name = 'phenobarbital' AND d.phenobarbital = 'Y') OR
    (s.substance_name = 'propofol' AND d.propofol = 'Y') OR
    (s.substance_name = 'pseudoephedrine' AND d.pseudoephedrine = 'Y') OR
    (s.substance_name = 'protonitazene' AND d.protonitazene = 'Y') OR
    (s.substance_name = 'quetiapine' AND d.quetiapine = 'Y') OR
    (s.substance_name = 'sertraline' AND d.sertraline = 'Y') OR
    (s.substance_name = 'tapentadol' AND d.tapentadol = 'Y') OR
    (s.substance_name = 'topiramate' AND d.topiramate = 'Y') OR
    (s.substance_name = 'tramadol' AND d.tramadol = 'Y') OR
    (s.substance_name = 'u-47700' AND d.u_47700 = 'Y') OR
    (s.substance_name = 'xylazine' AND d.xylazine = 'Y') OR
    (s.substance_name = 'zolpidem' AND d.zolpidem = 'Y');

-- --------------------------------------------------------------------------------
-- 6. POPULATE FATILITY LOCATIONS
-- --------------------------------------------------------------------------------

INSERT IGNORE INTO fatality_locations (
    fatality_id,
    residence_city_id, 
    injury_city_id,  
    death_city_id,
    residence_state_id,
    injury_state_id,
    death_state_id
)
SELECT 
    df.fatality_id, 
    res.city_id, 
    injury.city_id, 
    death.city_id,
    st_res.state_id,
    st_inj.state_id,
    st_dth.state_id
FROM accidental_drug_deaths_2012_2024 AS d
JOIN drug_fatalities df ON d.id = df.fatality_id
-- Residence
LEFT JOIN states AS st_res 
    ON TRIM(UPPER(d.residence_state)) = TRIM(UPPER(st_res.state_code))
LEFT JOIN cities AS res 
    ON TRIM(UPPER(d.residence_city)) = TRIM(UPPER(res.city_name)) 
    AND res.state_id = st_res.state_id
-- Injury
LEFT JOIN states AS st_inj 
    ON TRIM(UPPER(d.injury_state)) = TRIM(UPPER(st_inj.state_code))
LEFT JOIN cities AS injury 
    ON TRIM(UPPER(d.injury_city)) = TRIM(UPPER(injury.city_name)) 
    AND injury.state_id = st_inj.state_id
-- Death
LEFT JOIN states AS st_dth 
    ON TRIM(UPPER(d.death_state)) = TRIM(UPPER(st_dth.state_code))
LEFT JOIN cities AS death 
    ON TRIM(UPPER(d.death_city)) = TRIM(UPPER(death.city_name)) 
    AND death.state_id = st_dth.state_id;