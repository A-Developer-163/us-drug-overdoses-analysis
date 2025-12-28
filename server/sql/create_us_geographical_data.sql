-- loading in the state, county, city data
create table if not exists us_state_county_city (
state_code Varchar(2),
county varchar(120),
city varchar (120)
);

LOAD DATA LOCAL INFILE 'E:\Programming\Uni Programming\Oct-Apr-2025 retake\DADT-midterms\server\data\us_state_county_city.csv',
INTO TABLE us_state_county_city,
FIELDS TERMINATED BY ',' 
LINES TERMINATED BY '\n'