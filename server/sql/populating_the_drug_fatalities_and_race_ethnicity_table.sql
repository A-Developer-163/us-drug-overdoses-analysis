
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