# 142. A poll cycle whose every row is unreadable is an outage, not a final failure

Date: 2026-11-30

Status: accepted

## Question

A `poll()` of `AAPL` and `MSFT` gets a cycle in which every `AAPL` row has a null key, or a
`poll()` of `dm.ALL` gets a cycle in which the library can read no row. Until now `AAPL` stopped
being read for good, and the `dm.ALL` table failed at once, though the next cycle reads a new
answer from Massive. Should such a cycle end the symbol or the table?

## Options

1. Keep failing at once.
2. Count it as an outage, as a cycle Massive answers with a server error: keep polling, and
   fail only once the outage lasts `max_outage`.

And for a `fetch()` or `history()` that follows a watchlist: (a) `poll()` only; (b) both.

## Ruling

Option 2 with (a), decided by the owner in the coordinating chat session on 2026-11-30. A
`poll()` cycle whose every row is withheld under `LOG` or `IGNORE` counts as an outage, for one
symbol or for a `dm.ALL` table; it keeps being polled and fails only once the outage lasts
`max_outage`. The withheld rows are still listed in `m.problems()`. Under `RAISE` the table
still fails at once. A `fetch()` or `history()` that follows a watchlist still fails a symbol
at once when every row it would receive is withheld. The source and level ruled in decision 129
stand.

## Reason

The ruling took the recommendation, whose reason was: a poll reads Massive's next answer each
cycle, which may be readable, while a followed read asks again for the same window and mostly
gets the same unreadable rows. No other reason was given.

## Consequences

A `poll()` table whose rows stay unreadable runs for up to `max_outage` before it fails, its
`m.problems()` rows saying why meanwhile.

## Rule

`docs/configuration.md`, "Symbols that fail" and "Problems that fail the whole table".
