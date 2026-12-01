# 151. Does a snapshot answer any ticker with an `error` value other than NOT_FOUND and NOT_ENTITLED?

Date: 2026-11-30

Status: open

Unknown: whether the unified snapshot (`/v3/snapshot`) or the indices snapshot
(`/v3/snapshot/indices`) ever answers a ticker with a row whose `error` is a value Massive's
documentation does not show. Massive documents the field as a free string and shows only
`NOT_FOUND` ("Ticker not found.") and `NOT_ENTITLED` ("Not entitled to this ticker.") in its
examples. A delisted ticker, an expired option contract, or a ticker of a class the endpoint
does not serve might get another value.

Meanwhile the library reads the two documented values by name (`unavailable_symbols` and
`refused_symbols`) and reports any other value as `undocumented_errors`, Massive's answer it
cannot explain and never a refusal: the symbol gets no rows while the answer lasts, the others
are served, and
`m.problems()` quotes Massive's code and message. A value this check finds goes into
`ERROR_ROW_VALUES` with the cause it is, or gets a new cause, and until then is reported as
undocumented.

Verified by `test_every_error_value_a_snapshot_answers_is_documented` and
`test_a_list_request_with_an_unentitled_ticker` in `tests/ingest/test_rest_integration.py`. The
first reads each snapshot through the library for tickers chosen to provoke odd answers and
fails on any `undocumented_errors` row of `m.problems()`, quoting it; the second sends each
list endpoint a request through the wire client and fails on a row whose `error` the set lacks,
quoting the row. Both record every error row Massive sent. Each needs whatever plan the key
holds: a refusal skips it, quoting Massive.
