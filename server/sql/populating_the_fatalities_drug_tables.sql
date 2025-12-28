INSERT IGNORE INTO substances (substance_name)
VALUES 
    ('heroin'),
    -- ('heroin_death_certificate_dc'),
    ('cocaine'),
    ('fentanyl'),
    ('fentanyl_analogue'),
    ('oxycodone'),
    ('oxymorphone'),
    ('ethanol'),
    ('hydrocodone'),
    ('benzodiazepine'),
    ('methadone'),
    ('methamphetamine'),
    ('amphetamine'),
    ('tramadol'),
    ('hydromorphone'),
    ('morphine_non_heroin'),
    ('xylazine'),
    ('gabapentin'),
    ('opiate_nos'),
    ('heroin_morphine_codeine');
    
-- =======================================================
INSERT ignore INTO fatality_substances (fatality_id, substance_id)
SELECT 
    df.fatality_id, 
    s.substance_id
FROM accidental_drug_deaths_2012_2024 d
JOIN drug_fatalities df ON d.id = df.fatality_id
JOIN substances s ON s.substance_name IN (
    'heroin', 'cocaine', 'fentanyl', 'fentanyl analogue', 'oxycodone', 
    'oxymorphone', 'ethanol', 'hydrocodone', 'benzodiazepine', 'methadone', 
    'methamphetamine', 'amphetamine', 'tramadol', 'hydromorphone', 
    'morphine not heroin', 'xylazine', 'gabapentin', 'opiate nos', 
    'heroin morphine codeine'
)
WHERE 
    (s.substance_name = 'heroin' AND d.heroin = 'Y') OR
    (s.substance_name = 'cocaine' AND d.cocaine = 'Y') OR
    (s.substance_name = 'fentanyl' AND d.fentanyl = 'Y') OR
    (s.substance_name = 'fentanyl analogue' AND d.fentanyl_analogue = 'Y') OR
    (s.substance_name = 'oxycodone' AND d.oxycodone = 'Y') OR
    (s.substance_name = 'oxymorphone' AND d.oxymorphone = 'Y') OR
    (s.substance_name = 'ethanol' AND d.ethanol = 'Y') OR
    (s.substance_name = 'hydrocodone' AND d.hydrocodone = 'Y') OR
    (s.substance_name = 'benzodiazepine' AND d.benzodiazepine = 'Y') OR
    (s.substance_name = 'methadone' AND d.methadone = 'Y') OR
    (s.substance_name = 'methamphetamine' AND d.methamphetamine = 'Y') OR
    (s.substance_name = 'amphetamine' AND d.amphetamine = 'Y') OR
    (s.substance_name = 'tramadol' AND d.tramadol = 'Y') OR
    (s.substance_name = 'hydromorphone' AND d.hydromorphone = 'Y') OR
    (s.substance_name = 'morphine not heroin' AND d.morphine_not_heroin = 'Y') OR
    (s.substance_name = 'xylazine' AND d.xylazine = 'Y') OR
    (s.substance_name = 'gabapentin' AND d.gabapentin = 'Y') OR
    (s.substance_name = 'opiate nos' AND d.opiate_nos = 'Y') OR
    (s.substance_name = 'heroin morphine codeine' AND d.heroin_morphine_codeine = 'Y');