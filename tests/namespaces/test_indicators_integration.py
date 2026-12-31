"""Live checks of the indicators against Massive: which values a range returns, and bad arguments.

`test_stock_values_keep_their_days_across_the_evening_open` asserts its answer. Each other test
sends a value the library could refuse before any request straight to Massive's
REST endpoint through the wire client, and records Massive's status, message, and row count
(`evidence`), ending with a verdict line: ERROR, EMPTY, or DATA (`tests/_live/bad_values.py`).
Those are marked `settles`: they assert only that Massive answered, and the owner reads
the verdict. ERROR means Massive judges the value itself; EMPTY, or DATA that does not answer
the request, means it would return wrong or empty data with no error. How to run these tests
is in `docs/live-tests.md`.
"""

from __future__ import annotations

import itertools
from datetime import UTC, date, datetime, time, timedelta
from typing import TYPE_CHECKING, Any

import pytest

import deephaven_massive as dm
from tests._live import bad_values
from tests._live.calendar import NEW_YORK, is_trading_day

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping
    from typing import TypeAlias

    from deephaven.table import Table

    from deephaven_massive._massive import RestClient

pytestmark = pytest.mark.integration

# Fixture types, repeated in each live module: test modules may not import from conftest.
Evidence: TypeAlias = "Callable[[str], None]"
RestRows: TypeAlias = (
    "Callable[[str, Mapping[str, object], Mapping[str, object]], list[dict[str, Any]]]"
)
TableRows: TypeAlias = "Callable[[Table], list[dict[str, Any]]]"

_RANGE = "/v2/aggs/ticker/{stocksTicker}/range/{multiplier}/{timespan}/{from}/{to}"


def _trading_day(millis: int) -> date:
    """Return the trading day of a raw stock day bar, whose stamp may be the evening before.

    Returns:
        The New York date three hours after the stamp: a day opens at 00:00, or from 2026-12-07 at
        21:00 on the evening before.
    """
    opens = datetime.fromtimestamp(millis / 1000, UTC) + timedelta(hours=3)
    return opens.astimezone(NEW_YORK).date()


@pytest.mark.verifies("61")
@pytest.mark.requests(2)
@pytest.mark.parametrize(
    ("timespan", "first", "last"),
    [
        pytest.param(dm.Timespan.DAY, date(2026, 12, 2), date(2026, 12, 24), id="days-across"),
        pytest.param(dm.Timespan.DAY, date(2026, 12, 8), date(2026, 12, 10), id="days-after"),
        pytest.param(dm.Timespan.WEEK, date(2026, 11, 16), date(2026, 12, 25), id="weeks-across"),
    ],
)
def test_stock_values_keep_their_days_across_the_evening_open(
    live_session: dm.MassiveSession,
    *,
    timespan: dm.Timespan,
    first: date,
    last: date,
    rest_rows: RestRows,
    table_rows: TableRows,
    evidence: Evidence,
) -> None:
    """Whether daily and weekly stock values stay on their days across 2026-12-07.

    From that day Massive stamps a stock value at 21:00 New York time on the evening before, and
    compares a request's bounds with that stamp. Reads AAPL's as-traded 2-bar moving averages
    through the library for a range of dates. Passes when it returns one value for every trading
    day of the range, or every week that starts in it, on that day, or on the week's Monday, and
    each value is the mean of the last two closes of Massive's raw 1-day bars. A missing first
    value, or one from after the range, fails. 2 requests for each range.
    """
    query = live_session.indicators.sma(
        "AAPL", 2, timespan=timespan, adjusted=False, start=first, end=last, order=dm.Order.ASC
    )
    rows = table_rows(query.fetch(wait=True))
    params = {"stocksTicker": "AAPL", "multiplier": 1, "timespan": "day"}
    params |= {"from": first - timedelta(days=21), "to": last}
    raw = rest_rows(_RANGE, params, {"adjusted": False, "sort": "asc", "limit": 50_000})
    closes = {_trading_day(bar["t"]): float(bar["c"]) for bar in raw}
    if timespan is dm.Timespan.WEEK:
        # Each day's close replaces the one before it in the same week, so the week's last stays.
        closes = {day - timedelta(days=day.weekday()): close for day, close in closes.items()}
        days = [first + timedelta(days=n) for n in range(0, (last - first).days, 7)]
    else:
        every = [first + timedelta(days=n) for n in range((last - first).days + 1)]
        days = [day for day in every if is_trading_day(day)]
    means = {day: (closes[before] + closes[day]) / 2 for before, day in itertools.pairwise(closes)}
    found = [(r["TimestampStart"], r["Value"]) for r in rows]
    evidence(f"{timespan.value} values from {first} to {last}: {found}")
    midnights = [datetime.combine(day, time(), NEW_YORK).timestamp() for day in days]
    assert [start for start, _ in found] == [round(m) * 1_000_000_000 for m in midnights]
    for day, (_, value) in zip(days, found, strict=True):
        evidence(f"{day}: value {value}, mean of closes {means[day]}")
        assert value == pytest.approx(means[day], rel=1e-9), f"the value of {day}"


@pytest.mark.verifies("144")
@pytest.mark.requests(2)
def test_hourly_stock_values_of_a_date_start_the_evening_before(
    live_session: dm.MassiveSession,
    *,
    rest_rows: RestRows,
    table_rows: TableRows,
    evidence: Evidence,
) -> None:
    """Whether a date of hourly stock values runs from 21:00 New York time on the evening before.

    Reads AAPL's as-traded hourly 2-bar moving average of Wednesday 2026-12-09, and Massive's raw
    hour bars around it. Passes when the library returns one value for every hour bar from 21:00
    on Tuesday to 21:00 on Wednesday, at least one of them before midnight, and each value's
    `Date` is Wednesday. 2 requests.
    """
    day = date(2026, 12, 9)
    query = live_session.indicators.sma(
        "AAPL",
        2,
        timespan=dm.Timespan.HOUR,
        adjusted=False,
        start=day,
        end=day,
        order=dm.Order.ASC,
    )
    rows = table_rows(query.fetch(wait=True))
    params = {"stocksTicker": "AAPL", "multiplier": 1, "timespan": "hour"}
    params |= {"from": day - timedelta(days=1), "to": day + timedelta(days=1)}
    raw = rest_rows(_RANGE, params, {"adjusted": False, "sort": "asc", "limit": 50_000})
    midnight = round(datetime.combine(day, time(), NEW_YORK).timestamp()) * 1000
    hour = 3_600_000
    opens, closes = midnight - 3 * hour, midnight + 21 * hour
    bars = [bar["t"] * 1_000_000 for bar in raw if opens <= bar["t"] < closes]
    starts = [r["TimestampStart"] for r in rows]
    evidence(f"hourly values of {day}: {starts}")
    evidence(f"Massive's hour bars from 21:00 the evening before: {bars}")
    assert bars, "Massive returned no hour bar of the day"
    assert bars[0] < midnight * 1_000_000, "no hour bar from the evening before"
    assert starts == bars
    assert {r["Date"] for r in rows} == {day.isoformat()}


@pytest.mark.settles("90")
@pytest.mark.requests(1)
def test_massive_answers_an_indicator_timespan_of_second(
    live_rest: RestClient, *, evidence: Evidence
) -> None:
    """What Massive answers to AAPL's simple moving average with `timespan=second`.

    The library refuses every timespan the indicator paths do not list (they list `minute`
    to `year`). DATA cannot be compared with the request: read the rows' timestamps.
    """
    assert bad_values.ask_all(live_rest, bad_values.INDICATOR_TIMESPAN, evidence)


@pytest.mark.settles("91")
@pytest.mark.requests(1)
def test_massive_answers_an_indicator_window_of_0(
    live_rest: RestClient, *, evidence: Evidence
) -> None:
    """What Massive answers to AAPL's simple moving average with `window=0`.

    The library refuses a window below 1. Massive answered it with HTTP 200 and an empty
    body, which `ask` records as EMPTY. DATA cannot be compared with the request: read the
    values.
    """
    assert bad_values.ask_all(live_rest, bad_values.WINDOW, evidence)
