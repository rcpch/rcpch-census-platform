import pytest

from deprivation_scores.general_functions.quantile import (
    QUANTILE_NAMES,
    quantile_for_rank,
)


@pytest.mark.parametrize(
    "country,year,total",
    [
        ("england", 2019, 32844),
        ("england", 2025, 33755),
        ("wales", 2019, 1909),
        ("scotland", 2020, 6976),
        ("northern_ireland", 2017, 890),
    ],
)
@pytest.mark.parametrize("groups", QUANTILE_NAMES)
def test_quantile_boundaries(country, year, total, groups):
    def band(rank):
        return quantile_for_rank(rank, groups, country, year)["data_quantile"]

    assert band(1) == 1
    assert band(total) == groups
    for group in range(1, groups):
        last_rank = total * group // groups
        assert band(last_rank - 1) == group
        assert band(last_rank) == group
        assert band(last_rank + 1) == group + 1


@pytest.mark.parametrize(
    "rank,expected",
    [(6750, 1), (6751, 1), (6752, 2), (13502, 2), (20253, 3), (27004, 4), (33755, 5)],
)
def test_english_2025_quintiles_match_paired_imd_deciles(rank, expected):
    assert quantile_for_rank(rank, 5, "england", 2025)["data_quantile"] == expected
