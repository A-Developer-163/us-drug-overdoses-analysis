"""
This module provides a single source of truth for column names used across
the data cleaning and database import scripts.
"""

SUBSTANCE_COLUMNS = [
    'heroin', 'cocaine', 'fentanyl', 'fentanyl_analogue', 'oxycodone',
    'oxymorphone', 'ethanol', 'hydrocodone', 'benzodiazepine', 'methadone',
    'meth/amphetamine', 'amphet', 'tramad', 'hydromorphone',
    'morphine_(not_heroin)', 'xylazine', 'gabapentin', 'opiate_nos',
    'heroin/morph/codeine', 'bupren', 'codeine', 'mdma', 'buprenorphine',
    'pcp', 'ketamine', 'mitragynine', 'others'
]

DRUG_EXTRA_COLUMNS = [
    'heroin_death_certificate_(dc)',
    'any_opioid',
    'other_opioid',
    'other',
]

SEX_COLUMN = 'sex'
RACE_COLUMN = 'race'
ETHNICITY_COLUMN = 'ethnicity'
AGE_COLUMN = 'age'

DEMOGRAPHIC_COLUMNS = [
    SEX_COLUMN,
    RACE_COLUMN,
    ETHNICITY_COLUMN,
    AGE_COLUMN,
]

LOCATION_PREFIXES = ['residence', 'injury', 'death']

CITY_COLUMNS = [f'{prefix}_city' for prefix in LOCATION_PREFIXES]
COUNTY_COLUMNS = [f'{prefix}_county' for prefix in LOCATION_PREFIXES]
STATE_COLUMNS = [f'{prefix}_state' for prefix in LOCATION_PREFIXES]

RESIDENCE_STATE_COLUMN = 'residence_state'
INJURY_STATE_COLUMN = 'injury_state'
DEATH_STATE_COLUMN = 'death_state'

ALL_LOCATION_COLUMNS = CITY_COLUMNS + COUNTY_COLUMNS + STATE_COLUMNS

GEO_COLUMNS = ['residencecitygeo', 'injurycitygeo', 'deathcitygeo']

INJURY_PLACE_COLUMN = 'injury_place'

DATE_COLUMN = 'date'
CAUSE_OF_DEATH_COLUMN = 'cause_of_death'
DESCRIPTION_OF_INJURY_COLUMN = 'description_of_injury'
OTHER_SIGNIFICANT_CONDITIONS_COLUMN = 'other_significant_conditions'
MANNER_OF_DEATH_COLUMN = 'manner_of_death'

DEATH_INFO_COLUMNS = [
    DATE_COLUMN,
    CAUSE_OF_DEATH_COLUMN,
    DESCRIPTION_OF_INJURY_COLUMN,
    OTHER_SIGNIFICANT_CONDITIONS_COLUMN,
    MANNER_OF_DEATH_COLUMN,
]

LOCATION_COLUMN = 'location'
LOCATION_IF_OTHER_COLUMN = 'location_if_other'

ALL_STRING_COLUMNS = (
    DEMOGRAPHIC_COLUMNS +
    ALL_LOCATION_COLUMNS +
    GEO_COLUMNS +
    [INJURY_PLACE_COLUMN] +
    DEATH_INFO_COLUMNS +
    SUBSTANCE_COLUMNS +
    DRUG_EXTRA_COLUMNS +
    [LOCATION_COLUMN, LOCATION_IF_OTHER_COLUMN]
)

COLUMNS_TO_DROP = [
    'manner_of_death',
    'location',
    'location_if_other',
    'any_opioid',
    'other_opioid',
    'residencecitygeo',
    'injurycitygeo',
    'deathcitygeo',
    'other',
]
