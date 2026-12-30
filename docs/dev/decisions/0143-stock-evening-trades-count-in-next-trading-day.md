# 143. A stock's trades from 21:00 count in the next trading day

Date: 2026-12-30

Status: accepted

## Question

US stocks have traded overnight since 2026-12-06. Which `Date` does a trade at 21:30 New York time on
a Monday get, and which range of dates returns it?

## Options

- The next trading day: `Date` is Tuesday, and Tuesday's range and flat file hold the trade. A user
  who wants the calendar day must pass times instead of dates.
- Wait for Massive to answer a report first: evening trades stay dated a day early until then.
- The calendar date: `Date` stays Monday, and disagrees with the market and with Massive's daily bars.

## Ruling

From 2026-12-07 a stock's trades, quotes, and other ticks, its second, minute, and hour bars,
and the indicators computed on those bars count in the trading day the market gives them. That day
starts at 21:00 New York time on the evening before. `Date`, date ranges, and flat-file reads all
follow it. Earlier days, daily and longer bars, and other asset classes keep their days. Decided on
2026-12-30 in the project's chat, on a decision card for issue #796.

## Reason

The exchanges' rules, Massive's documentation, and Massive's REST, flat-file, and streamed data agree
on the day.

## Consequences

`Date` can be the day after the date of `Timestamp`, so a user who wants the clock's date filters on
the time. A 1-day bar still runs from 00:00 to 00:00, though it holds trades from three hours before.

## Rule

`docs/datasets/README.md`, "start", and the `Date` column of the stock dataset pages.
