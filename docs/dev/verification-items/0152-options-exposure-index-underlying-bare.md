# 152. Do the options exposure endpoints take and write an index underlying bare?

Date: 2026-11-30

Status: open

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

Verified by `test_exposure_takes_and_writes_an_index_underlying_bare` in
`tests/namespaces/test_options_integration.py`, on a plan that includes the exposure endpoints.
It reads one row of each endpoint for `underlying_ticker=SPX` and for `I:SPX` through the wire
client, asserts that each `SPX` page has a row that writes `SPX`, and asserts that
`m.options.exposure_by_underlying(["I:SPX", "AAPL"])` gives a row with `Symbol` `I:SPX`.
