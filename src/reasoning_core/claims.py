from enum import Enum


class ClaimType(Enum):
    OBSERVATIONAL = "observational"
    RELATIONAL = "relational"
    STRESS_INDICATIVE = "stress_indicative"

    # Forbidden but required to exist
    PREDICTIVE = "predictive"
    PRESCRIPTIVE = "prescriptive"
