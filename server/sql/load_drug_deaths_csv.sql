Use dadt_drug_deaths_db;
LOAD DATA LOCAL INFILE 'E:/Programming/Uni Programming/Oct-Apr-2025 retake/DADT-midterms/data/Accidental_Drug_Related_Deaths_2012-2024.csv' 
INTO TABLE accidental_drug_death_csv
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;