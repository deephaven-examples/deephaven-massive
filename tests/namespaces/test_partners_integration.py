"""Live checks of the partner datasets against Massive: Benzinga's consensus and calls.

Each test records what Massive sent (`evidence`). Raw rows from the wire REST client serve
where the question is whether a field is on the wire at all, which the library's table would
hide behind its own error. How to run these tests is in `docs/live-tests.md`.
"""

from __future__ import annotations

from collections import Counter
from typing import TYPE_CHECKING, Any, Final

import pytest

from deephaven_massive._massive import Transport, source
from tests._live import calendar

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import TypeAlias

    from deephaven.table import Table

    import deephaven_massive as dm
    from deephaven_massive._massive import RestClient
    from deephaven_massive.queries import FetchQuery

pytestmark = pytest.mark.integration

# Fixture type, repeated in each live module: test modules may not import from conftest.
Evidence: TypeAlias = "Callable[[str], None]"
TableRows: TypeAlias = "Callable[[Table], list[dict[str, Any]]]"

_CONSENSUS: Final = "/benzinga/v1/consensus-ratings/{ticker}"
_CONSENSUS_TICKERS: Final = ("AAPL", "MSFT", "NVDA")
"""Three widely covered stocks, each with a consensus from many analysts."""


@pytest.mark.verifies("68")
@pytest.mark.requests(3)
def test_every_consensus_row_names_its_ticker(*, live_rest: RestClient, evidence: Evidence) -> None:
    """Whether every Benzinga consensus-ratings row carries `ticker`, as the library requires.

    The vendor's schema marks `ticker` optional, but the library makes each consensus row's
    `ticker` its `Symbol` and its `poll()` key, so a row without one fails the call. Reads the
    consensus of three stocks raw, one request each, charged to the Stocks bucket as the
    library charges them, and records each row's `ticker`. Reading it: a pass confirms the
    library; a row without `ticker`, or with another stock's, fails the test, and then the
    dataset needs another key. When Massive refuses a request, the test skips, quoting it.
    """
    rest_path = source(Transport.REST, _CONSENSUS)
    for ticker in _CONSENSUS_TICKERS:
        rows = live_rest.get(rest_path, {"ticker": ticker}, {}, bucket="stocks").rows
        sent = [row.get("ticker") for row in rows]
        evidence(f"{ticker}: {len(rows)} rows, tickers {sent}")
        assert rows, f"{ticker}: no consensus row"
        assert all(value == ticker for value in sent), f"{ticker}: rows name {sent}"


_CALL_KEYS: Final = {
    "calls": ("BenzingaCallId",),
    "transcripts": ("BenzingaCallId", "TranscriptionMode"),
    "live_transcripts": ("BenzingaCallId", "Status", "Sequence"),
}
"""Each conference-call dataset's `poll()` keys."""


def _call_rows(
    query: FetchQuery,
    name: str,
    *,
    session: dm.MassiveSession,
    table_rows: TableRows,
    evidence: Evidence,
) -> list[dict[str, Any]]:
    """Read a conference-call dataset, and fail if a row is withheld or two rows share a key.

    Returns:
        The rows.
    """
    rows = table_rows(query.fetch(wait=True))
    times = sorted(str(r["Timestamp"]) for r in rows)
    evidence(f"{name}: {len(rows)} rows, {dict(Counter(r['Status'] for r in rows))}")
    evidence(f"{name}: times {times[:1]} to {times[-1:]}")
    keys = Counter(tuple(r[column] for column in _CALL_KEYS[name]) for r in rows)
    shared = {key: count for key, count in keys.items() if count > 1}
    evidence(f"{name}: {len(shared)} keys of more than one row: {dict(list(shared.items())[:10])}")
    problems = [(r["Cause"], r["Detail"]) for r in table_rows(session.problems())]
    evidence(f"{name}: problems {problems[:5]}")
    assert not problems
    assert not shared
    return rows


@pytest.mark.verifies("157")
@pytest.mark.requests(1)
def test_benzinga_calls_have_unique_ids(
    live_session: dm.MassiveSession, *, table_rows: TableRows, evidence: Evidence
) -> None:
    """Whether each conference call is one row, with a start time.

    Reads the last 1,000 calls that started by today and records their statuses and times, every
    key two rows share, and the rows the library withheld (a row without a start time). Passes
    when there are none of the last two. A refusal skips the test, quoting Massive.
    """
    query = live_session.partners.benzinga.calls(end=calendar.today(), limit=1000)
    assert _call_rows(
        query, "calls", session=live_session, table_rows=table_rows, evidence=evidence
    )


@pytest.mark.verifies("157")
@pytest.mark.requests(4)
def test_benzinga_transcripts_have_one_row_per_call_and_mode(
    live_session: dm.MassiveSession, *, table_rows: TableRows, evidence: Evidence
) -> None:
    """Whether a call's live and post-call transcripts are its only two rows.

    Reads the last 300 transcripts of calls that started by today and records what the calls
    test does, with the count of each `TranscriptionMode` and of the calls that have both.
    Passes when no key repeats and no row was withheld. Skips when no call has both modes, since
    the rows then can't show that the mode tells them apart. A refusal skips, quoting Massive.
    """
    query = live_session.partners.benzinga.transcripts(end=calendar.today(), limit=300)
    rows = _call_rows(
        query, "transcripts", session=live_session, table_rows=table_rows, evidence=evidence
    )
    evidence(f"modes: {dict(Counter(str(r['TranscriptionMode']) for r in rows))}")
    both = [call for call, n in Counter(r["BenzingaCallId"] for r in rows).items() if n > 1]
    evidence(f"calls with two rows: {len(both)}: {both[:5]}")
    if not both:
        pytest.skip("no call read has both a live and a post-call transcript")


@pytest.mark.verifies("157")
@pytest.mark.requests(3)
def test_benzinga_live_sentences_have_unique_numbers(
    live_session: dm.MassiveSession, *, table_rows: TableRows, evidence: Evidence
) -> None:
    """Whether a call's live rows are told apart by their status and sequence.

    Reads up to 2,000 rows of the last 48 hours, then only the rows that mark a call's start or
    end, and records what the calls test does, with the `Sequence` of those marks. Passes when no
    key repeats and no row was withheld. Skips when there is no sentence or no mark: Massive
    keeps the rows for 48 hours after a call. A refusal skips the test, quoting Massive.
    """
    live = live_session.partners.benzinga.live_transcripts
    rows = _call_rows(
        live(limit=2000),
        "live_transcripts",
        session=live_session,
        table_rows=table_rows,
        evidence=evidence,
    )
    only_marks = live(limit=1000, filters={"status.any_of": "started,live_completed"})
    marks = _call_rows(
        only_marks,
        "live_transcripts",
        session=live_session,
        table_rows=table_rows,
        evidence=evidence,
    )
    evidence(f"marks: {[(r['Status'], r['Sequence'], r['Sentence']) for r in marks[:10]]}")
    if not marks or not any(r["Status"] == "in_progress" for r in rows):
        pytest.skip("no call of the last 48 hours has both sentences and a start or end mark")
