# 155. Does each index feed's flat file hold the combined file's rows of its indices?

Date: 2026-12-29

Status: open

Unknown: whether the bar files of one index feed (`us_indices_cboe_main/minute_aggs_v1`) hold the
rows the combined file (`us_indices/minute_aggs_v1`) has for that feed's indices, cut at the same
midnight. The combined minute file of a date holds its Chicago day (item 145). Massive documents
the feeds' files with the same columns and says nothing of the day they cover.

Meanwhile `history()` reads a feed's file as it reads the combined one: as the Chicago day of its
date. If a feed's minute file were cut at another midnight, a window of New York days would lose
the hour from 00:00 to 01:00 at its start.

Verified by `test_an_index_feed_s_file_holds_the_combined_file_s_rows` in
`tests/namespaces/test_indices_integration.py`, which compares the rows of two indices of each
feed in the day files and in the minute files.
