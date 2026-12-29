# 63. Bars of several days count calendar days

Date: 2026-10-29

Status: settled 2026-10-30: AAPL's 2-day bars

Settled 2026-10-30: AAPL's 2-day bars.

Read again on 2026-12-29: they still count calendar days, from the first trading day of the range
requested. From 2026-12-07 each stock bar is stamped at 21:00 New York time on the evening before
its first trading day, so the stamp no longer says where the bar starts. AAPL's 2-day bar stamped
Sunday 2026-12-13 21:00 holds Monday alone when the range starts on Friday 12-11, and Monday and
Tuesday when it starts on Saturday 12-12. A range from the Christmas holiday counted from Monday
12-28.

So the library reads the first day from the bars: one stamped for the first weekday of the range
shows that the count began there, and one stamped at 00:00, before the change, starts on its own
date. Applied to the 641 bars of several days read that day, it places 630, and the 122 of them
whose days were all read as 1-day bars hold exactly those days' volume. It leaves out the other 11
with a WARNING, since their ranges start on a holiday, on a day a thinly traded stock did not trade,
or at 21:00, which the library never requests.

Massive uses the market's first trading day in the bar, not the stock's own. Counted from Monday
12-07, AAIB's 5-day bar of 12-12 to 12-16 is stamped Sunday 12-13 21:00, though AAIB first traded
on Wednesday 12-16. ACGCW's is stamped the same way.
