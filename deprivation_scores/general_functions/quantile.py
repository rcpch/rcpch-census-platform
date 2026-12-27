from typing import Literal, Optional
import math

QUANTILE_NAMES = {
    2: "median",
    3: "tertile",
    4: "quartile",
    5: "quintile",
    6: "sextile",
    7: "septile",
    8: "octile",
    10: "decile",
    12: "duodecile",
    18: "hexadecile",
    20: "vigintile",
}


def quantile_for_rank(
    rank: int,
    requested_quantile: int,
    country: Literal["england", "scotland", "wales", "northern_ireland"],
    year: Optional[int] = None,
):
    """
    Returns a quantile against a rank
    Params
    rank: decimal - usually an int but some ranks in scotland can be decimals if LSOAs have no data
    quantile: int must be less than/equal to 20, corresponding to one of [2,3,4,5,6,7,8,10,12,18,20]:
    country: str must be one of ['england', 'scotland', 'wales', 'northern_ireland']
    year: int - the IMD year (e.g., 2019 or 2025 for England) to determine correct LSOA count
    """

    if int(requested_quantile) not in QUANTILE_NAMES.keys():
        raise ValueError(f"{requested_quantile} is not a valid quantile.")

    # English LSOA counts differ by IMD year
    english_rank_totals = {
        2019: 32844,  # 2011 LSOAs
        2025: 33755,  # 2021 LSOAs
    }
    welsh_rank_total = 1909
    scottish_rank_total = 6976
    northern_ireland_total = 890

    country_rank = 0
    if country == "england":
        # Default to 2019 if year not specified
        imd_year = int(year) if year else 2019
        country_rank = english_rank_totals.get(imd_year, 32844)
    elif country == "wales":
        country_rank = welsh_rank_total
    elif country == "scotland":
        country_rank = scottish_rank_total
    elif country == "northern_ireland":
        country_rank = northern_ireland_total
    else:
        raise ValueError("No country supplied")

    # Ranks start at one. An exact cut-off belongs to the lower band.
    data_quantile = math.ceil(rank * int(requested_quantile) / country_rank)

    return {
        "rank": rank,
        "requested_quantile": int(requested_quantile),
        "requested_quantile_name": QUANTILE_NAMES.get(int(requested_quantile)),
        "data_quantile": data_quantile,
        "country": country,
        "year": year,
        "error": None,
    }
