# 155. Does each index feed's flat file hold the combined file's rows of its indices?

Date: 2026-12-29

Status: settled 2026-12-29: the day and minute files do; a feed's values file holds the Chicago day of its date, and the combined values file only part of the New York day

Unknown until then: whether the files of one index feed (such as
`us_indices_cboe_main/minute_aggs_v1`) hold the rows the combined file (`us_indices/minute_aggs_v1`)
has for that feed's indices, cut at the same midnight. The combined minute file of a date holds its
Chicago day (item 145). Massive documents the feeds' files with the same columns and says nothing
of the day they cover.

Day and minute files: on 2026-12-21, two tickers of each of the nine feeds (one of CME Dow Jones)
had the same rows, by ticker, window start, and close, as the combined file. The minutes of
`I:AAVE100` (Cboe CCCY) and `I:A1BSC` (CME Dow Jones) ran from 01:00 New York time to 00:59 the
next day, the Chicago day.

Values files, read for `I:AAVE100` on 16 dates from 2026-07-15 to 2026-12-28:

- The Cboe CCCY file held the Chicago day on every date, weekends included. The newest file,
  2026-12-28, read on 2026-12-29, stopped at 22:59 New York time.
- The combined file held rows from 00:00 to 20:59 New York time in the winter dates where the
  read reached the index, and from 00:55 to 20:10 on the two July dates. The three weekend dates had
  no combined file.
- The whole combined file of 2026-12-21 (13,478 indices) had no row of any index after 20:59. It
  had every index of the feeds' day files but four of Cboe FTSE: `I:BXRC`, `I:BXRD`, `I:BXRT`, and
  `I:CLLR`.
- For the 12 indices compared on 2026-12-21, values at a time both files hold agree, except that
  the combined file writes some with float noise (`90.23740000000001` for `90.2374`). Two Cboe
  Morningstar indices had the same values at stamps 5 to 15 ms apart.

So `history()` reads a feed's values file as the Chicago day of its date, and a window of New York
days also reads the file of the day before. It reads the combined values file as the New York day,
which loses no row the file holds.

A listing of December 2026, from the 1st to the 28th, found a file for every day in the values, minute,
and day folders of all nine feeds, weekends and 12-25 included. A file of a day without data holds
only its header. Six feeds had weekend rows: Nasdaq GIDS had 2,877 day bars on Sunday 12-20 and none
on Saturday. The combined values folder had no weekend file. So `history()` treats a missing weekend
file of a named feed as it does a missing weekday file. Earlier months were not listed.

The feeds overlap little. A read of the 2026-12-16 day files found the 13,474 tickers of the combined
file to be those of the nine feeds together, with one ticker, `I:DWCCTR`, in two of them (CME Dow
Jones and Nasdaq GIDS), whose rows differ.

Verified by `test_an_index_feed_s_file_holds_the_combined_file_s_rows` and
`test_an_index_feed_s_values_file_holds_its_chicago_day` in
`tests/namespaces/test_indices_integration.py`.
