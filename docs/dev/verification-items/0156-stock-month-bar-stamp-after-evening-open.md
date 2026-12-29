# 156. Where does Massive stamp a stock month bar whose month begins after 2026-12-07?

Date: 2026-12-29

Status: open

From trading day 2026-12-07 Massive stamps a stock 1-day bar at 21:00 New York time on the evening
before, and a week bar there for its first trading day (items 33 and 50). No month, quarter, or
year had begun since when this was written: the December 2026 bar is stamped 12-01 00:00.

The library accepts 00:00 on the 1st, and 21:00 on the evening before the period's first trading
day: for January 2027, 2026-12-31 for Friday the 1st or 2027-01-03 for Monday the 4th, the first
trading day after the holiday. Each gives the same window, the calendar period, so neither answer
changes a bar. Any other stamp is withheld with a WARNING, and the library then needs the new form.

Settled by the stocks integration test
`test_month_bars_keep_their_month_after_the_evening_open`, run once January 2027 has ended. It needs
a stocks plan.
