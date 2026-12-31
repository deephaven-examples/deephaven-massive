"""The root of an option's ticker, which tells an ordinary contract from the others.

Massive lists every contract on an underlying together. Beside SPY's ordinary contracts (root
`SPY`) are binary options (root `B1SPY`), and after a spin-off or a special dividend, adjusted
contracts (such as root `DELL1`). Those rarely trade, so a live test that needs a contract with
data picks one by its root.
"""

from __future__ import annotations

from typing import Final

__all__ = ["option_root"]

_OCC_TAIL: Final = 15
"""Characters of an OCC symbol after its root: the expiry (6), the type (1), the strike (8)."""


def option_root(ticker: str) -> str:
    """Return an OCC option symbol's root.

    Args:
        ticker: The symbol, with or without Massive's `O:` prefix.

    Returns:
        Such as `"DELL1"` for `"O:DELL1211119C00050000"`.
    """
    return ticker.removeprefix("O:")[:-_OCC_TAIL]
