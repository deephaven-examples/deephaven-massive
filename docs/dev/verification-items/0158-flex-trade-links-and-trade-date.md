# 158. Do a day's FLEX trades hold every package header their legs name, all dated that day?

Date: 2026-12-29

Status: settled 2026-12-29: on 2026-12-28 every leg's header and every adjusted trade was among the day's rows, and every `date` was the New York date of its `timestamp`

Unknown until then: whether a one-day `history()` of `m.options.flex_trades()` holds the package
header of every leg in it, and whether Massive's `date` is always the New York date of the trade's
`timestamp`. Massive's page describes the links and the date, and its sample has a header and one
leg of the same day.

Evidence, from live reads of 2026-12-29: 2026-12-28 had 1,529 rows, each with its own id: 60
single-leg trades, 276 package headers, and 1,193 legs, all from exchange 302 (Cboe). No leg
lacked its header, no adjustment lacked its trade, and every row was dated 2026-12-28. Massive
writes an index underlying bare (`SPX`, `NDX`). In five minutes of streaming that afternoon, one
SPX package arrived as its header and two legs, linked the same way. A header's `package_id` is its
own `id`.

So the docstring's example joins legs to their headers within one day. A REST row's `Date` is
Massive's `date` where the row has one. A streamed row, whose message has no date, gets the New
York date of its `Timestamp`.

Verified by `test_flex_trade_history_links_every_leg_and_adjustment` in
`tests/namespaces/test_options_integration.py`, which reads the last trading day. It needs a key
whose plan includes FLEX trades.
