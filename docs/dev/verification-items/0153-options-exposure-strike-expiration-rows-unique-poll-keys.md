# 153. Does Massive send one exposure row per underlying, day, and strike or expiration?

Date: 2026-11-30

Status: open

Unknown: whether `/options/v1/analytics/strike` sends one row per `underlying_ticker`, `date`,
and `strike_price`, and `/options/v1/analytics/expiration` one per `underlying_ticker`, `date`,
and `expiration_date`. Massive's pages say a row sums every expiration at a strike, or every
contract of an expiration, over every root on the underlying, which implies one row per key, but
two cases could repeat one: `SPX` and `SPXW` share strikes and expirations, and `DJT` names both
a stock and an index.

Meanwhile `m.options.exposure_by_strike().poll()` keeps one row per `Symbol`, `Date`, and
`StrikePrice`, and `exposure_by_expiration().poll()` one per `Symbol`, `Date`, and
`ExpirationDate`. If Massive repeated a key, the poll table would keep only the last of the
repeated rows, and the poll keys would need the field that tells them apart; `fetch()` keeps
every row either way.

Verified by `test_exposure_rows_are_unique_per_strike_and_expiration` in
`tests/namespaces/test_options_integration.py`, on a plan that includes the exposure endpoints.
It reads the latest day's exposure by strike and by expiration for `SPX` and for `DJT` through
the wire client, records each page's row count and every repeated key, and asserts there is
none.
