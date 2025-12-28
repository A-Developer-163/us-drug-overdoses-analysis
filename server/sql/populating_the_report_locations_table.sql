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



