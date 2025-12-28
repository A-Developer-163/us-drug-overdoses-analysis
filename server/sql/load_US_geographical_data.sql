-- loading in the state, county, city data
show global variables like 'local_infile';
SET GLOBAL local_infile = 1;


LOAD DATA LOCAL INFILE 'E:/Programming/Uni Programming/Oct-Apr-2025 retake/DADT-midterms/server/data/us_state_county_city.csv'
INTO TABLE us_state_county_city
FIELDS TERMINATED BY ',' 
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

show global variables like 'local_infile';
SET GLOBAL local_infile = 0;