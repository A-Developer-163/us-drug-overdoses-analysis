-- =====================================================================
-- ETL SCRIPT: POPULATE DRUG FATALITIES DATA WAREHOUSE
-- =====================================================================
-- Purpose: Transforms raw 'accidental_drug_deaths' data into a normalized 
--          schema including lookup tables, a main fact table, and junctions.
-- =====================================================================

-- -------------------------------------------------------------------------
-- 1. POPULATE LOCATION DIMENSIONS (States, Counties, Cities)
-- -------------------------------------------------------------------------
-- Assumption: Source table 'us_state_county_city' is clean and standardized.

-- Populate States
INSERT IGNORE INTO states (state_code)
SELECT DISTINCT TRIM(state_code) 
FROM us_state_county_city;

-- Populate Counties (linked to States)
INSERT IGNORE INTO counties (state_id, county_name)
SELECT DISTINCT 
    s.state_id, 
    TRIM(u.county) AS county_name
FROM us_state_county_city AS u
JOIN states s ON u.state_code = s.state_code;

-- Populate Cities (linked to States and Counties)
-- Note: LEFT JOIN ensures cities are captured even if county match is ambiguous/missing
INSERT IGNORE INTO cities (state_id, county_id, city_name)
SELECT DISTINCT 
    s.state_id, 
    c.county_id, 
    TRIM(u.city) AS city_name
FROM us_state_county_city AS u
JOIN states s ON u.state_code = s.state_code
LEFT JOIN counties c ON u.county = c.county_name AND s.state_id = c.state_id;


-- -------------------------------------------------------------------------
-- 2. POPULATE DEMOGRAPHIC LOOKUP TABLES
-- -------------------------------------------------------------------------

-- Populate Races
INSERT IGNORE INTO races (race_name)
SELECT DISTINCT TRIM(race) 
FROM accidental_drug_deaths_2012_2024;

-- Populate Ethnicities
INSERT IGNORE INTO ethnicities (ethnicity_name)
SELECT DISTINCT TRIM(ethnicity) 
FROM accidental_drug_deaths_2012_2024;

INSERT IGNORE INTO date_types (type_name)
SELECT DISTINCT TRIM(date_type)
FROM accidental_drug_deaths_2012_2024
WHERE date_type IS NOT NULL 
AND TRIM(date_type) != '';
-- -------------------------------------------------------------------------
-- 3. POPULATE MAIN FACT TABLE (drug_fatalities)
-- -------------------------------------------------------------------------
-- Logic: Converts raw string data to foreign keys. 
-- Fix: Uses LEFT JOINs for demographics to prevent losing records if 
--      race/ethnicity data is missing or dirty.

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
    CAST(d.age AS UNSIGNED),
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


-- -------------------------------------------------------------------------
-- 4. POPULATE SUBSTANCES LOOKUP TABLE
-- -------------------------------------------------------------------------
-- Logic: Standardized naming (underscores) to match source data columns 
--        and specific combination substances.

INSERT IGNORE INTO substances (substance_name)
VALUES 
    -- Standardized Single Values
    ('2-a'),
    ('4-anpp'),
    ('6-mam'),
    ('amphetamine'),
    ('bath salts'),
    ('benzodiazepine'),
    ('bromazolam'),
    ('buprenorphine'),
    ('bupropion'),
    ('butalbital'),
    ('cathinone'),
    ('chlorpheniramine'),
    ('clozapine'),
    ('cocaine'),
    ('codeine'),
    ('difluoroethane'),
    ('diphenhydramine'),
    ('doxycycline'),
    ('ethanol'),
    ('etonitazene'),
    ('fentanyl'),
    ('fentanyl_analogue'),
    ('gabapentin'),
    ('ghb'),
    ('hexadrone'),
    ('heroin'),
    ('heroin_morphine_codeine'), -- Kept if Python preserved this specific combined flag
    ('hydrocodone'),
    ('hydromorphone'),
    ('ketamine'),
    ('lsd'),
    ('loperamide'),
    ('mdma'),
    ('meperidine'),
    ('methadone'),
    ('methamphetamine'),
    ('methoxyphencyclidine'),
    ('metonitazine'),
    ('mitragynine'),
    ('morphine'),
    ('morphine_not_heroin'),
    ('n-ethyl-pentylone'),
    ('opiate'),
    ('opiate_nos'),
    ('opioid'),
    ('other'),
    ('oxycodone'),
    ('oxymorphone'),
    ('paroxetine'),
    ('pcp'), -- Phencyclidine mapped from Python
    ('phenobarbital'),
    ('phencyclidine'),
    ('propofol'),
    ('pseudoephedrine'),
    ('protonitazene'),
    ('quetiapine'),
    ('sertraline'),
    ('tapentadol'),
    ('topiramate'),
    ('tramadol'),
    ('u-47700'),
    ('xylazine'),
    ('zolpidem');
-- -------------------------------------------------------------------------
-- 5. POPULATE JUNCTION TABLE (fatality_substances)
-- -------------------------------------------------------------------------
-- Logic: Direct 1-to-1 mapping. 
-- If the substances table has 'heroin', we check the 'heroin' column in the data.
-- No complex splitting or OR-ing of multiple source columns is required.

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
    (s.substance_name = 'heroin_morphine_codeine' AND d.heroin_morphine_codeine = 'Y') OR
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
    (s.substance_name = 'pcp' AND d.pcp = 'Y') OR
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

-- -------------------------------------------------------------------------
-- 6. POPULATE FATILITY LOCATIONS
-- -------------------------------------------------------------------------
-- Logic: Links the fatality fact table to city dimension keys for 
--         Residence, Injury, and Death locations.
-- Note: Assumes source table columns are named residence_city, injury_city, death_city.

INSERT IGNORE INTO fatality_locations (
    fatality_id,
    residence_city_id, 
    injury_city_id,  
    death_city_id
)
SELECT 
    df.fatality_id, 
    res.city_id, 
    injury.city_id, 
    death.city_id
FROM accidental_drug_deaths_2012_2024 AS d
JOIN drug_fatalities AS df ON d.id = df.fatality_id

-- Join Residence Location
LEFT JOIN states AS st_res ON d.residence_state = st_res.state_code
LEFT JOIN cities AS res 
    ON d.residence_city = res.city_name 
    AND res.state_id = st_res.state_id

-- Join Injury Location
LEFT JOIN states AS st_inj ON d.injury_state = st_inj.state_code
LEFT JOIN cities AS injury 
    ON d.injury_city = injury.city_name 
    AND injury.state_id = st_inj.state_id

-- Join Death Location
LEFT JOIN states AS st_dth ON d.death_state = st_dth.state_code
LEFT JOIN cities AS death 
    ON d.death_city = death.city_name 
    AND death.state_id = st_dth.state_id;