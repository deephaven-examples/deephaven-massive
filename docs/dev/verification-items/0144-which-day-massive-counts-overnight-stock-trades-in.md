# 144. Which trading day counts a stock trade made between 21:00 and midnight?

Date: 2026-11-17

Status: settled 2026-12-29: in the next trading day, from 21:00 New York time on 2026-12-06

Unknown: whether Massive counts a stock trade made between 21:00 and midnight New York time in
its calendar date or in the next trading day. The overnight session that makes such trades
starts on Sunday 2026-12-06. Massive's blog post of 2026-08-26 says trades "reported between 9pm
ET and midnight will count under the next calendar date". No page of Massive's API documentation
says which day its day bars and daily flat files count them in.

Until then the library kept the calendar date. Each row below changes if Massive counts those
trades in the next trading day. Changing the first two is a public change:

| The library until then | If Massive counts 21:00 to midnight in the next day |
|---|---|
| A stock tick's or intraday bar's `Date` is the New York date of its time | A 21:00 trade's `Date` is not its trading day |
| A stock 1-day bar spans 00:00 to 00:00 of its date | The bar's `TimestampStart` is three hours after its first trade |
| A range reads the stock flat files of the New York dates it covers | A range ending between 21:00 and midnight misses rows in the next day's file |

Settled 2026-12-29, by raw reads of REST, the flat files, and the stream:

- `/v3/trades` and minute bars requested by date run from 21:00 New York time on the evening before
  to 20:00, from 2026-12-07 on, and from 04:00 to 20:00 before. A Sunday and Christmas Day return
  nothing. Trades printed just after 20:00:00 stay in the day that ends.
- All 15 minute files of 2026-12-07 to 2026-12-28 start at 21:00 on the evening before, and the
  trades files hold the same days for the symbols read.
- KO's day-bar volume equals the sum of its trades under that rule, within 4 shares on 4 of 5 days;
  corrected trades explain the fifth.
- The stream's volume for the day starts over in the overnight session: SPY's was 16,245,758 at
  14:14 on 2026-12-29 and 25,365 at 21:08.

Massive documents the day
([REST](https://massive.com/docs/rest/stocks/overview),
[flat files](https://massive.com/docs/flat-files/stocks/overview)), and so do Nasdaq's rule (SEC
release 34-104563) and the consolidated tape's plan (34-105780). There is no overnight session
before a weekday holiday.

The library now dates stock ticks and intraday bars by that day, and its date ranges and flat-file
reads follow it. A 1-day bar keeps 00:00 to 00:00. `test_a_date_of_stock_rows_is_massive_s_trading_day`
and `test_overnight_stock_trades_stream` in `tests/namespaces/test_stocks_integration.py` check it. The
first needs a plan with stock trades and flat files, Stocks Developer or higher. The second needs
real-time trades, such as Stocks Advanced. For the indicators,
`test_hourly_stock_values_of_a_date_start_the_evening_before` in
`tests/namespaces/test_indicators_integration.py` checks it, on any plan that has the stock
indicators and bars of that date.

One exception: a few quotes priced at zero, from 20:55 to 20:58, are filed under the evening's own
date by REST and under the next date by the quote files. The library gives them the evening's date, so
a flat-file read of that one day lacks them.
