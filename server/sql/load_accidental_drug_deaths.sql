-- create database from file
USE accidental_drug_db
LOAD DATA LOCAL INFILE 'E:/Programming/Uni Programming/Oct-Apr-2025 retake/DADT-midterms/server/data/cleaned_accidental_drug_related_deaths_2012-2024.csv' 
INTO TABLE accidental_drug_deaths_2024_2012
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;