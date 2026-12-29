# 50. Stock 1-day bar stamps per source

Date: 2026-10-28

Status: settled 2026-12-29: from 2026-12-07 range, `/prev`, and day file 21:00 New York time on the evening before, grouped daily 20:00 of the day (17:00 on a half day). Earlier days: range and day file 00:00, grouped daily 16:00, `/prev` 04:00 (16:00 until at least 2026-11-02)

Settled 2026-11-02: range and day file 00:00, grouped daily and `/prev` 16:00 New York time.

Settled again 2026-11-17: the live run of `tests/namespaces/test_stocks_integration.py`
(`test_stock_day_and_longer_bar_stamps_from_rest`) found `/prev` stamping AAPL's 2026-11-16 bar
at 2026-11-16T09:00:00Z, 04:00 New York time, with the values the range serves for that day at
00:00 (largest relative error 1.7e-08); grouped daily still stamps 16:00. The library accepts
04:00 for a stock 1-day bar beside 00:00, 13:00, and 16:00, and moves it to 00:00 of its day.

Settled again 2026-12-29, by raw reads of every source: Massive moved the stock trading day to
21:00 New York time on the evening before, from 2026-12-07 (issue #920). Range bars of SPY, NVDA,
and KO and all rows of the day files of 2026-12-07 to 2026-12-28 are stamped there, `/prev` too,
and grouped daily is stamped at 20:00 of the day, on the 2026-12-24 half day at 17:00. The files
and bars of 2026-12-01 to 2026-12-04 keep 00:00 and grouped daily 16:00. Massive documents the
range's and the day file's stamp
([REST](https://massive.com/docs/rest/stocks/overview),
[flat files](https://massive.com/docs/flat-files/stocks/overview)). The library moves a 21:00
stamp to 00:00 of the next day, and a 20:00 or 17:00 stamp to 00:00 of its own.

A range request by milliseconds selects bars by trading day: 00:00 to 24:00 of 2026-12-08 returned
the bars of 2026-12-08 and 2026-12-09. The library drops the second by its day.

Week bars moved too: SPY's and KO's are stamped Sunday 21:00 from the week of 2026-12-07, and
Sunday 00:00 before.
