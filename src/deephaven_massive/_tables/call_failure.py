"""Whether one symbol's failure fails its whole call or table, and the error the call fails with.

A read that serves each symbol on its own (a static `fetch()` or `history()` of a list, a
`poll()` cycle, a `fetch()` or `history()` that follows a symbol table) leaves a failed symbol
out and goes on with the others, unless the failure's cause is set to `RAISE`
(`fails_call`). Then the whole call or table fails, and for Massive's own answer about a
symbol (a refusal, or an error its documentation does not show) with the setting that reads
the others (`answer_raised`, `call_failure`). A refusal of the feed never reaches here: it
fails the whole read as it happens (`_ingest/symbol_reads.py`, `fails_followed_read`).
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from deephaven_massive._enums import OnError
from deephaven_massive._error_policy import policy_hint
from deephaven_massive._errors import (
    RowDataError,
    UnavailableSymbolError,
    UndocumentedAnswerError,
    WithheldSymbolError,
    copy_error,
)
from deephaven_massive._on_error import effect_of
from deephaven_massive._tables.symbol_retry import (
    failure_cause,
    is_massive_answer,
    is_symbol_refusal,
)

if TYPE_CHECKING:
    from deephaven_massive._error_policy import ResolvedPolicy
    from deephaven_massive._errors import MassiveError

__all__ = ["answer_raised", "call_failure", "fails_call"]


def fails_call(error: MassiveError, policy: ResolvedPolicy) -> bool:
    """Tell whether one symbol's failure fails its whole call or table, not only the symbol.

    A failure whose cause the call set to `RAISE` does: a refused symbol under
    `refused_symbols`, a symbol Massive answered with an error its documentation does not
    show (`UndocumentedAnswerError`) under `undocumented_errors`, a symbol Massive has no data
    for (`UnavailableSymbolError`) under `unavailable_symbols`, and a withheld or unrequested
    row (`RowDataError`, made only under its cause). Any other failure is the symbol's own, a
    symbol whose rows were all withheld (`WithheldSymbolError`) included: a read raises a
    `RowDataError` at a row whose cause is `RAISE`, so such a symbol's rows were all withheld
    under `LOG` or `IGNORE`.

    Args:
        error: A symbol's failure, as its request or its planning gave it.
        policy: The call's resolved policy.

    Returns:
        True for a failure of the whole call.
    """
    if isinstance(error, WithheldSymbolError):
        return False
    if isinstance(error, UnavailableSymbolError):
        return effect_of(policy.unavailable_symbols).fails
    if isinstance(error, UndocumentedAnswerError):
        return effect_of(policy.undocumented_errors).fails
    if isinstance(error, RowDataError):
        return True
    return is_symbol_refusal(error) and effect_of(policy.refused_symbols).fails


def answer_raised(error: MassiveError, symbol: str | None) -> MassiveError:
    """Return the error a call raises for Massive's answer about one symbol under `RAISE`.

    For a refused symbol under `refused_symbols=RAISE`, or one Massive answered with an error
    its documentation does not show under `undocumented_errors=RAISE`, and only while another
    symbol of the call may still be read: when every symbol failed so, the call fails under
    any setting, and the first symbol's error is raised as it is.

    Args:
        error: Massive's answer about the symbol, as its `m.problems()` row gives it: a
            refusal (`is_symbol_refusal`) or an `UndocumentedAnswerError`.
        symbol: The symbol, as the call named it; None for a ticker of a read that named
            none (`dm.ALL`), which the user can't remove.

    Returns:
        A copy of `error` that ends with the setting that reads the others, such as
        `"... Remove I:VIX, or, to read the others, pass
        on_error=dm.ErrorPolicy(refused_symbols=dm.OnError.LOG) to the call or to
        dm.MassiveConfig."`.
    """
    cause = failure_cause(error).traits.policy
    assert cause is not None  # a refusal's and an undocumented answer's causes have a setting
    purpose = "To read the others" if symbol is None else f"Remove {symbol}, or, to read the others"
    hint = policy_hint(OnError.LOG, cause, purpose=purpose)
    return copy_error(error, f"{error} {hint}")


def call_failure(symbol: str, error: MassiveError, policy: ResolvedPolicy) -> MassiveError | None:
    """Return the error one symbol's failure fails its call with, while others may be read.

    Args:
        symbol: The symbol, as the call named it.
        error: Its failure.
        policy: The call's resolved policy.

    Returns:
        None for a failure that is the symbol's own (`fails_call`); Massive's answer about
        the symbol with the setting that reads the others (`answer_raised`); else `error`.
    """
    if not fails_call(error, policy):
        return None
    return answer_raised(error, symbol) if is_massive_answer(error) else error
