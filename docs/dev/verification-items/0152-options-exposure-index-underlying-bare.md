# 152. Do the options exposure endpoints take and write an index underlying bare?

Date: 2026-11-30

Status: settled 2026-12-01: each exposure endpoint takes an index underlying bare and writes it bare (`underlying_ticker=SPX` gives rows of `SPX`, `I:SPX` gives none), so the library's bare request and its `I:` by the contracts list hold

Unknown: whether `/options/v1/analytics/underlying`, `/options/v1/analytics/strike`, and
`/options/v1/analytics/expiration` (`m.options.exposure_by_underlying()`,
`exposure_by_strike()`, and `exposure_by_expiration()`) take an index underlying bare
(`underlying_ticker=SPX`) rather than as `I:SPX`, and write it bare in their rows'
`underlying_ticker`, as the greeks (item 146) and the open interest by underlying do. Massive's
pages describe the field only as "The ticker of the underlying asset (e.g., AAPL)", and their
samples show stocks (`AAPL`, `AMD`).

Meanwhile the library sends an index bare, as it does to the open interest by underlying, and
gives each row's bare `underlying_ticker` its `I:` by the contracts list, one lookup per ticker
(`IndexPrefix.BY_UNDERLYING`). If Massive took only `I:SPX`, `exposure_by_strike("I:SPX")`
would read no rows; if it wrote `I:SPX`, the lookup would be asked about a prefixed ticker and
the rows' `Symbol` would be wrong.

Settled by `test_exposure_takes_and_writes_an_index_underlying_bare` in
`tests/namespaces/test_options_integration.py`, on a plan that includes the exposure endpoints.
It reads one row of each endpoint for `underlying_ticker=SPX` and for `I:SPX` through the wire
client, asserts that each `SPX` page has a row that writes `SPX`, and asserts that
`m.options.exposure_by_underlying(["I:SPX", "AAPL"])` gives a row with `Symbol` `I:SPX`.

Evidence, from the owner's run of 2026-12-01 03:22 UTC on `main` at `50fcdd39`: each of the
three endpoints gave a row for `underlying_ticker=SPX` that wrote `SPX`, for 2026-11-27, and
no row for `underlying_ticker=I:SPX`. The library's `exposure_by_underlying(["I:SPX", "AAPL"])`
for 2026-11-27 gave rows of `I:SPX` (open interest 25,384,121) and `AAPL` (5,448,917), with no
problem reported.

The same run shows that both datasets date open interest alike. `AAPL`'s exposure open interest for 2026-11-27,
5,448,917 with `ExcludedOpenInterest` 0, is the figure
`m.options.open_interest_by_underlying("AAPL")` gives for 2026-11-27 (2026-11-25 gave
5,416,805).

Reads of 2026-12-29 at 13:23 New York time show that the date is the day of publication, as the
exposure field text says ("as published the morning of date, for the prior trading day's close"):
`/options/v1/open-interest/underlying` already had a row for that day, before its close. A read at
15:14 gave `AAPL` 4,931,802 for 2026-12-29. The endpoints' page text ("The `date` field is the
trading session each figure is for") is wrong.

The totals around an expiration agree, but don't prove it alone, since a session's closing figure
may still count the contracts that expire that day. `AAPL`'s total fell on the trading day after
each monthly expiration (5,799,806 for 2026-11-20, then 5,121,169 for 2026-11-23). No trading day
from 2026-11-16 lacked a row, and the 2026-11-27 figures were unchanged, so the dating did not
switch. `test_open_interest_falls_on_the_trading_day_after_a_monthly_expiration` in the same file
fails if that pattern changes, in either dataset.

One read doesn't fit: on the evening of 2026-11-30 the latest `date` of both datasets was
2026-11-27, where a row dated 2026-11-30 was due that morning. The cause is unknown; Massive may
have loaded that day late.
