USE accidental_drug_db;

CREATE TABLE IF NOT EXISTS accidental_drug_deaths_2024_2012 (   -- kept the original name
    `date`                     TEXT,
    -- date_type                  VARCHAR(50),
    age                        SMALLINT,
    sex                        ENUM('Female', 'Male', 'Unknown') DEFAULT 'Unknown',
    race                       VARCHAR(50),
    ethnicity                  VARCHAR(50),
    residence_city             VARCHAR(100),
    residence_county           VARCHAR(100),
    residence_state            CHAR(2),
    injury_city                VARCHAR(100),
    injury_county              VARCHAR(100),
    injury_state               CHAR(2),
    injury_place               VARCHAR(255),
    description_of_injury      TEXT,
    death_city                 VARCHAR(100),
    death_county               VARCHAR(100),
    death_state                CHAR(2),
    location                   VARCHAR(255),
    -- location_if_other          VARCHAR(255),
    cause_of_death             VARCHAR(255),
    -- manner_of_death            VARCHAR(50),
    other_significant_conditions TEXT,

    /* ---------- Boolean‑style columns now stored as ENUM('Y','N') ---------- */
    heroin                     ENUM('Y','N') DEFAULT 'N',
    heroin_death_certificate_dc ENUM('Y','N')
                               DEFAULT 'N',
    cocaine                    ENUM('Y','N') DEFAULT 'N',
    fentanyl                   ENUM('Y','N') DEFAULT 'N',
    fentanyl_analogue          ENUM('Y','N') DEFAULT 'N',
    oxycodone                  ENUM('Y','N') DEFAULT 'N',
    oxymorphone                ENUM('Y','N') DEFAULT 'N',
    ethanol                    ENUM('Y','N') DEFAULT 'N',
    hydrocodone                ENUM('Y','N') DEFAULT 'N',
    benzodiazepine             ENUM('Y','N') DEFAULT 'N',
    methadone                  ENUM('Y','N') 
                               DEFAULT 'N',
    meth_amphetamine           ENUM('Y','N') 
                               DEFAULT 'N',
    amphet                     ENUM('Y','N') 
                               DEFAULT 'N',
    tramad                     ENUM('Y','N') 
                               DEFAULT 'N',
    hydromorphone              ENUM('Y','N') 
                               DEFAULT 'N',
    morphine_not_heroin        ENUM('Y','N') 
                               DEFAULT 'N',
    xylazine                   ENUM('Y','N') 
                               DEFAULT 'N',
    gabapentin                 ENUM('Y','N') 
                               DEFAULT 'N',
    opiate_nos                 ENUM('Y','N') 
                               DEFAULT 'N',
    heroin_morph_codeine       ENUM('Y','N') 
                               DEFAULT 'N',
    -- other_opioid               ENUM('Y','N') 
                              -- DEFAULT 'N',
                               DEFAULT 'N'
    -- other_flag                 ENUM('Y','N') 
                              -- DEFAULT 'N',
    /* -------------------------------------------------------------------- */

    -- residencecitygeo           VARCHAR(255),
    -- injurycitygeo              VARCHAR(255),
    -- deathcitygeo               VARCHAR(255)
);