# 61. The stamps of indicator values of a day or longer per class

Date: 2026-10-29

Status: open

Checked as the class's range bars; any other stamp is kept with a WARNING. Settled by the stocks and
crypto integration tests.

Read on 2026-12-29 for a stock, AAPL's SMA: daily values from 2026-12-07 are stamped at 21:00 New
York time on the evening before their day, and weekly ones at 21:00 on their Sunday; earlier ones,
and every monthly value so far, keep 00:00. `timestamp.gte` and `timestamp.lt` select by trading day
when sent as dates, and by the stamp when sent as milliseconds. The library withholds the 21:00
values with a WARNING.
