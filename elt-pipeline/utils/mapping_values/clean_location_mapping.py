# ── clean_mappings.py ──────────────────────────────────────────────────────
CITY_MAP = {
    "6340": "GROTON",
    "ANSONICA": "ANSONIA",
    "BAKERSVILE": "BAKERSVILLE",
    "BRIDEPORT" : "BRIDGEPORT",
    "BRYAM": "BYRAM",
    "COSCOB": "COS COB",
    "BROADBROOK": "BROAD BROOK",
    "COVENTRY CT 06238": "COVENTRY",
    "CT FARMINGTON": "FARMINGTON",
    "DANILESON" : "DANIELSON",
    "E HARTFORD": "EAST HARTFORD",
    "E HARTFORD,": "EAST HARTFORD",
    "HTFD": "HARTFORD",
    "EASTFORD": "EAST HARTFORD",
    "EASTHAVEN": "EAST HAVEN",
    "GLASTONBURY CT": "GLASTONBURY",
    "GROTON LONG POINT":"GROTON",
    "JEWITT CITY":"JEWETT CITY",
    "LA PLACE": "LAPLACE",
    "MYSTIC - STONINGTON": "STONINGTON",
    "N HAVEN": "NEW HAVEN",
    "NO HAVEN": "NEW HAVEN",
    "N. STONINGTON": "NORTH STONINGTON",
    "NEW LONDON CT": "NEW LONDON",
    "NORTH WINDAM": "NORTH WINDHAM",
    "ROBESINONIA": "ROBESONIA",
    "NEW BRIT": "NEW BRITAIN",
    "NEW PRESTON MARBLE DALE": "NEW PRESTON",
    "MANSFIELD CENTER":"MANSFIELD",
    "MT VERNON": "MOUNT VERNON",
    "OLS SAYBROOK": "OLD SAYBROOK",
    "PAMPLIN ": "PAMPLIN CITY",
    "POMFRET CENTER": "POMFRET",
    "PORT CHESTER ": "PORTCHESTER",
    "PUTAM": "PUTNAM",
    "PRSOPECT": "PROSPECT",
    "S GLASTONBURY": "SOUTH GLASTONBURY",
    "SAKEM": "SALEM",
    "SARATOGA SPGS": "SARATOGA SPRINGS",
    "STAFFORD SPGS": "STAFFORD SPRINGS",
    "STARTFORD": "STRATFORD",
    "STORRS MANSFIELD": "STORRS",
    "THOMASATON": "THOMASTON",
    "TOLLAND, CT":"TOLLAND",
    "TORRINGTOM":"TORINGTON",
    "TORRINGTON":"TORINGTON",
    "TORRNGTON":"TORINGTON",
    "VERNON ROCKVL": "VERNON ROCKVILLE",
    "VERNON-ROCKVILLE": "VERNON ROCKVILLE",
    "W HAVEN": "WEST HAVEN",
    "W HARTFORD": "WEST HARTFORD",
    "WATEBURY": "WATERBURY",
    "WATERBRUY": "WATERBURY",
    "WATERBURY, CT": "WATERBURY",
    "WEATHERSFIELD": "WETHERSFIELD",
    "WILIMANTIC": "WILLIMANTIC",
    "WILLIAMNTIC": "WILLIMANTIC",
    "WINDSOR LOCKS":"WINDSOR",
    "HOMELESS":  None,
    "nan":  None,
    "Unknown": None,
    "UNKNOWN": None
}

COUNTY_MAP = {
    "CHESAPEAKE CITY": "MARYLAND",
    "CT": "NEW HAVEN",
    # "NONE" is for independent cities
    "NORFOLK CITY": "NONE",
    "SUFFOLK CITY": "NONE",
    "USA": "HARTFORD",
    "WINDAM": "WINDHAM",
    "MNEW LONDON": "NEW LODNON",
    "nan":  None,
    "Unknown": None,
    "UNKNOWN": None
}

STATE_MAP = {
    "nan":  None,
    "CONNECTICUT": "CT",
    "MASSACHUSSETS": "MA",
    "UK":  None,
    "Unknown": None,
    "UNKNOWN": None
}

LOCATION_MAP = {
    # Exact matches that need no change
    "Assisted Living":      "Assisted Living",
    "Convalescent Home":    "Convalescent Home",
    "Nursing Home":         "Nursing Home",
    "Residence":            "Residence",
    "Shelter":              "Shelter",

    # Decedent's Home – two different quote chars
    "Decedent's Home":      "Decedent Home",
    "Decedent’s Home":      "Decedent Home",   # curly apostrophe

    # Hospital family – collapse to a single label
    "Hospital":                     "Hospital",
    "Hospital - Dead On Arrival":   "Hospital",
    "Hospital - ER/Outpatient":     "Hospital",
    "Hospital - Inpatient":         "Hospital",

    # Miss‑spelled hospital
    "Hiospital":            "Hospital",

    # Hospice family 
    "Hospice":              "Hospice",
    "Hospice Facility":    "Hospice",

    # Other
    "Other":                "Other",
    "Other (Specify)":      "Other",

    # Missing data
    "nan": None,
    "Unknown": None,
    "UNKNOWN": None
}
# ─────────────────────────────────────────────────────────────────────────────