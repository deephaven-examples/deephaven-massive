# 159. Does `overnightTrading` reach a contract that traded overnight, and which stock trade is it?

Date: 2026-12-29

Status: open

Unknown: whether Massive sends `overnightTrading` on an option's daily open and close
(`/v1/open-close/{optionsTicker}/{date}`), which its page documents, for a contract that traded
overnight. Also unknown is which trade a stock's value is. Massive's text is "The first price of
the ticker symbol in overnight trading.", with no word on which trades count.

Meanwhile the library puts what Massive sends in `OvernightTrading`, and a null where Massive
sends none. Its description is Massive's text.

Evidence, from live reads of 2026-12-29 for 2026-12-28: a stock's reply held the field, and the
column had the same number (`SPY` 738.7213, `AAPL` 344.89). The first trades Massive's history lists
from 21:00 the evening before were at other prices (739.6382 and 344.432), each for less than one
share. `O:SPY270115C00739000` had no `overnightTrading`, and the column was null.

Settled by `test_the_daily_open_close_has_the_first_overnight_price` in
`tests/namespaces/test_stocks_integration.py`, which records each stock's first trade, and by
`test_an_option_s_daily_open_close_holds_massive_s_overnight_price` in
`tests/namespaces/test_options_integration.py`, which skips when Massive sends no value.

The option test runs on any Options plan. The stock test's daily values come with any Stocks plan,
but its first trades need stock trade history, which Stocks Developer and higher include. Without
it the test checks the daily values, then skips.
