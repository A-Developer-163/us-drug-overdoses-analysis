-- ================================================================
-- accidental_drug_db Analytics & Reporting Views
-- ================================================================

-- ---------------------------------------------------------
-- 1. Time-Series & Trend Views
-- ---------------------------------------------------------

-- View: Monthly National Trend
-- Corrected 'date_of_death' to 'incident_date' to match the provided schema.
CREATE OR REPLACE VIEW v_monthly_trend AS
SELECT 
    DATE_FORMAT(incident_date, '%Y-%m-01') AS month,
    COUNT(*) AS death_count
FROM drug_fatalities
GROUP BY month
ORDER BY month DESC;

-- View: Yearly Extremes (Highest and Lowest Death Years)
-- Answers Question 4: The year with the highest amount of deaths and the year with the lowest
CREATE OR REPLACE VIEW v_extreme_years AS
(SELECT 'Highest' AS record_type, YEAR(incident_date) AS year_value, COUNT(*) AS total_deaths
FROM drug_fatalities
GROUP BY YEAR(incident_date)
ORDER BY total_deaths DESC
LIMIT 1)
UNION
(SELECT 'Lowest' AS record_type, YEAR(incident_date) AS year_value, COUNT(*) AS total_deaths
FROM drug_fatalities
GROUP BY YEAR(incident_date)
ORDER BY total_deaths ASC
LIMIT 1);

-- View: Seasonal Trend in Drug Deaths
-- Answers Question 5: Seasonal trend in drug deaths
CREATE OR REPLACE VIEW v_seasonal_trend AS
SELECT 
    CASE 
        WHEN MONTH(incident_date) IN (12, 1, 2) THEN 'Winter'
        WHEN MONTH(incident_date) IN (3, 4, 5) THEN 'Spring'
        WHEN MONTH(incident_date) IN (6, 7, 8) THEN 'Summer'
        WHEN MONTH(incident_date) IN (9, 10, 11) THEN 'Fall'
    END AS season,
    COUNT(*) AS death_count
FROM drug_fatalities
GROUP BY season
ORDER BY death_count DESC;

-- ---------------------------------------------------------
-- 2. Geographic Breakdown Views
-- ---------------------------------------------------------

-- View: State Breakdown
-- Joins fatality locations to states to get a count per state code.
CREATE OR REPLACE VIEW v_state_stats AS
SELECT 
    s.state_code, 
    COUNT(f.fatality_id) AS death_count
FROM drug_fatalities f
JOIN fatality_locations fl ON f.fatality_id = fl.fatality_id
JOIN cities c ON fl.death_city_id = c.city_id
JOIN states s ON c.state_id = s.state_id
GROUP BY s.state_code
ORDER BY death_count DESC;

-- ---------------------------------------------------------
-- 3. Demographic & Substance Analysis Views
-- ---------------------------------------------------------

-- View: Top Age Group
-- Answers Question 1: Age group with the largest amounts of deaths
CREATE OR REPLACE VIEW v_top_age_group AS
SELECT 
    CASE 
        WHEN age < 20 THEN 'Under 20'
        WHEN age BETWEEN 20 AND 29 THEN '20-29'
        WHEN age BETWEEN 30 AND 39 THEN '30-39'
        WHEN age BETWEEN 40 AND 49 THEN '40-49'
        WHEN age BETWEEN 50 AND 59 THEN '50-59'
        WHEN age >= 60 THEN '60 and over'
        ELSE 'Unknown'
    END AS age_group,
    COUNT(*) AS death_count
FROM drug_fatalities
WHERE age IS NOT NULL
GROUP BY age_group
ORDER BY death_count DESC
LIMIT 1;

-- View: Top 5 Substances
-- Answers Question 2: The 5 most common drugs found in accidental overdoses
CREATE OR REPLACE VIEW v_top_5_substances AS
SELECT 
    s.substance_name, 
    COUNT(fs.fatality_id) AS occurrence_count
FROM substances s
JOIN fatality_substances fs ON s.substance_id = fs.substance_id
GROUP BY s.substance_name
ORDER BY occurrence_count DESC
LIMIT 5;

-- View: Demographic Polysubstance Patterns
-- Answers Question 3: Analyzes average number of drugs involved per death by Race and Sex
CREATE OR REPLACE VIEW v_polysubstance_demographics AS
SELECT 
    r.race_name, 
    df.sex, 
    COUNT(df.fatality_id) AS total_deaths,
    AVG(sub_drug.drug_count) AS avg_drugs_per_fatality
FROM drug_fatalities df
JOIN races r ON df.race_id = r.race_id
JOIN (
    SELECT fatality_id, COUNT(substance_id) AS drug_count
    FROM fatality_substances
    GROUP BY fatality_id
) sub_drug ON df.fatality_id = sub_drug.fatality_id
GROUP BY r.race_name, df.sex
ORDER BY avg_drugs_per_fatality DESC;

-- View: Most Common Drug Combinations
-- Answers Question 6: Most common drug combination in fatalities
CREATE OR REPLACE VIEW v_common_combinations AS
SELECT 
    s1.substance_name AS drug_1, 
    s2.substance_name AS drug_2, 
    COUNT(*) AS combination_count
FROM fatality_substances fs1
JOIN fatality_substances fs2 
    ON fs1.fatality_id = fs2.fatality_id 
    AND fs1.substance_id < fs2.substance_id 
JOIN substances s1 ON fs1.substance_id = s1.substance_id
JOIN substances s2 ON fs2.substance_id = s2.substance_id
GROUP BY s1.substance_name, s2.substance_name
ORDER BY combination_count DESC
LIMIT 10;

-- View: Most Common Co-morbidities
-- Answers Question 7: The most common co-morbidity
CREATE OR REPLACE VIEW v_top_comorbidities AS
SELECT 
    TRIM(comorbidities) AS comorbidity_condition, 
    COUNT(*) AS frequency
FROM drug_fatalities
WHERE comorbidities IS NOT NULL 
  AND comorbidities != ''
GROUP BY comorbidity_condition
ORDER BY frequency DESC
LIMIT 5;