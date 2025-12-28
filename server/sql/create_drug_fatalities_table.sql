-- Sql victim_info creation database
USE accidental_drug_db;

-- creating the schema
 
create table if not exists races
(
    race_id  INT UNSIGNED not null Auto_Increment,
    race_name VARCHAR(50) not null unique,
    PRIMARY KEY (race_id)
);

-- Ethnicity Lookup Table
create table if not exists ethnicities
(
    ethnicity_id INT UNSIGNED not null Auto_Increment,
    ethnicity_name VARCHAR(50) not null unique,
    PRIMARY KEY (ethnicity_id )
);
-- drop table if exists drug_fatalities;

Create Table if not exists drug_fatalities
(
fatality_id INT UNSIGNED not NULL AUTO_INCREMENT,
age int unsigned,
race_id int unsigned, 
ethnicity_id int unsigned,
sex Enum("Female","Male") DEFAULT null,
date_of_death date not null,
-- location VARCHAR (255) Default null,
description_of_injury TEXT,
comorbidities TEXT,
cause_of_death VARCHAR(200),
PRIMARY KEY (fatality_id),
FOREIGN KEY (race_id) REFERENCES races(race_id),
FOREIGN KEY (ethnicity_id) REFERENCES ethnicities(ethnicity_id)
);
--

create table if not exists substances (
    substance_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    substance_name VARCHAR(120) NOT NULL UNIQUE
);

create table if not exists fatality_substances (
    fatality_id int unsigned not null,
    substance_id int unsigned not null,
	
    primary key (fatality_id, substance_id),
    FOREIGN KEY (fatality_id) REFERENCES drug_fatalities(fatality_id) ON DELETE CASCADE,
    FOREIGN KEY (substance_id) REFERENCES substances(substance_id)
);

CREATE INDEX idx_fatalities_date ON drug_fatalities(date_of_death);
