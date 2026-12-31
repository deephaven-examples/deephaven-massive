"""Tests of the option root the live tests pick contracts by."""

import pytest

from tests._live.option_tickers import option_root


@pytest.mark.parametrize(
    ("ticker", "root"),
    [
        ("O:SPY270115C00730000", "SPY"),
        ("SPY270115C00730000", "SPY"),
        ("O:B1SPY270115C00730000", "B1SPY"),  # a binary option on SPY
        ("O:DELL1211119C00050000", "DELL1"),  # an adjusted contract
        ("O:SPXW261231P07250000", "SPXW"),
    ],
)
def test_the_root_is_what_precedes_the_expiry(ticker: str, root: str) -> None:
    assert option_root(ticker) == root
