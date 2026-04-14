

# ── Sex ────────────────────────────────────────────────────────
SEX_MAP = {
    "X":  "null",
    "Unknown": "null",
    "nan": "null"  
}

# ── Race ───────────────────────────────────────────────────────
RACE_MAP = {
    # – Black ---------------------------------------------------
    "Black or African American": "Black",
    "Black or African American / American Indian Lenni‑Lenap": "Black",
    "Black or African American / American Indian Lenni​-​Lenape": "Black",
    "Black or African American / American Indian Lenni Lenape": "Black",
    #" Black Or African American / American Indian Lenni Lenape": "Black",
    "Other (Specify) Haitian": "Black",

    # – White --------------------------------------------------------
    "white": "White", 

    # – Indian -------------------------------------------------------
    "Asian Indian": "Indian",
    "Asian/Indian": "Indian",
    "Asian Indian/Indian": "Indian", 

    # – Alaska Native / American Indian -------------------------------
    "American Indian or Alaska Native": "Alaska Native",

    # – Native American -----------------------------------------------
    "Native American, Other": "Native American",
    "Native American,Other": "Native American",

    # – Asian ---------------------------------------------------------
    "Asian, Other": "Asian",
    "Other Asian": "Asian",
    "Other Asian (Specify)": "Asian",
    "Chinese": "Asian",
    "Korean": "Asian",
    "Japanese": "Asian",

    # – Other ---------------------------------------------------------
    "Other (Specify)": "Other",
    "Other (Specify) Portuguese, Cape Verdean": "Other",
    "Other (Specify) Puerto Rican": "Other",
}

# ── Ethnicity ───────────────────────────────────────────────────
ETHNICITY_MAP = {
    # – “None” (i.e., not Hispanic/Latino) -------------------------
    "No, not Spanish/Hispanic/Latino":  None,
    "Not Spanish/Hispanic/Latino":  None,
    "n": None,                       
    "Unknown": None,
    # – “Other” (non‑standard Hispanic answer) --------------------
    "Yes, other Spanish/Hispanic/Latino": "Other",
    "Yes, Other Spanish/Hispanic/Latino ( Specify)": "Other",
    "Other Spanish/Hispanic/Latino": "Other",

    # – Specific Hispanic groups ------------------------------------
    "Yes, Puerto Rican": "Puerto Rican",
    "Yes, Cuban": "Cuban",
    "Mexican, Mexican American, Chicano": "Mexican",
    "Yes, Mexican, Mexican American, Chicano": "Mexican",

    # – Generic label ------------------------------------------------
    "Hispanic": "Spanish/Hispanic/Latino",
}
