"""Tests for `_tables/symbol_spans.py`: the spans a read's troubled symbols hold, by cause."""

from __future__ import annotations

import dataclasses

import pytest

from deephaven_massive._enums import OnError
from deephaven_massive._error_policy import DEFAULT_POLICY
from deephaven_massive._errors import BrokenGuaranteeError
from deephaven_massive._tables.problem_events import ProblemCause
from deephaven_massive._tables.symbol_retry import SPAN_CAUSES
from deephaven_massive._tables.symbol_spans import SymbolSpans, _setting

REFUSED = ProblemCause.REFUSED_SYMBOLS
UNDOCUMENTED = ProblemCause.UNDOCUMENTED_ERRORS
FAILED = ProblemCause.SYMBOL_READ_FAILED
POLICY = dataclasses.replace(
    DEFAULT_POLICY, refused_symbols=OnError.RAISE, undocumented_errors=OnError.IGNORE
)


def spans() -> SymbolSpans:
    return SymbolSpans(dataset="stocks.trades", stream_id=7, where="call 7", policy=POLICY)


def test_a_symbol_s_span_starts_under_its_cause_with_the_read_s_setting_of_it() -> None:
    (failed, refused, undocumented) = spans().update(
        {REFUSED: {"XYZ": "refused"}, FAILED: {"ABC": "broken"}, UNDOCUMENTED: {"Q": "odd"}},
        field="Ticker",
        at=5,
        since=3,
    )
    assert (failed.cause, failed.dataset, failed.stream_id, failed.where) == (
        FAILED,
        "stocks.trades",
        7,
        "call 7",
    )
    assert (refused.policy, undocumented.policy, failed.policy) == (
        OnError.RAISE,
        OnError.IGNORE,
        None,
    )
    assert undocumented.spans["Q"].detail == "odd"
    span = refused.spans["XYZ"]
    assert (span.symbol, span.field, span.detail, span.since, span.rows) == (
        "XYZ",
        "Ticker",
        "refused",
        3,
        0,
    )


def test_only_a_changed_cause_is_returned_and_a_cause_left_out_ends_its_spans() -> None:
    tracked = spans()
    tracked.update({REFUSED: {"XYZ": "refused"}, FAILED: {"ABC": "broken"}}, at=1)
    assert tracked.update({REFUSED: {"XYZ": "refused"}, FAILED: {"ABC": "broken"}}, at=2) == ()
    (ended,) = tracked.update({REFUSED: {"XYZ": "refused"}}, at=3)
    assert (ended.cause, dict(ended.spans), ended.at) == (FAILED, {}, 3)


def test_a_cause_that_is_no_span_cause_is_a_defect() -> None:
    with pytest.raises(BrokenGuaranteeError, match="unreadable_keys"):
        spans().update({ProblemCause.UNREADABLE_KEYS: {"XYZ": "bad"}})


@pytest.mark.parametrize("cause", SPAN_CAUSES)
def test_every_span_cause_has_a_setting_or_none(cause: ProblemCause) -> None:
    # A span cause with a policy field takes the read's setting of it, by name.
    expected = None if cause.traits.policy is None else getattr(POLICY, cause.traits.policy)
    assert _setting(cause, POLICY) is expected


def test_a_setting_of_a_cause_that_is_no_span_cause_is_a_defect() -> None:
    with pytest.raises(BrokenGuaranteeError, match="unreadable_keys"):
        _setting(ProblemCause.UNREADABLE_KEYS, POLICY)
