# 63. Bars of several days count calendar days

Date: 2026-10-29

Status: settled 2026-10-30: AAPL's 2-day bars

Settled 2026-10-30: AAPL's 2-day bars.

Read again on 2026-12-29: they still count calendar days, from the first trading day of the range
requested. From 2026-12-07 each stock bar is stamped at 21:00 New York time on the evening before
its first trading day, so the stamp no longer says where the bar starts. AAPL's 2-day bar stamped
Sunday 2026-12-13 21:00 holds Monday alone when the range starts on Friday 12-11, and Monday and
Tuesday when it starts on Saturday 12-12. A range from the Christmas holiday counted from Monday
12-28, so placing these bars needs a holiday calendar. The library withholds them with a WARNING.
