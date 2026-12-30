"""The rules of the arguments many datasets share, which the dataset index prints.

Many dataset methods take the same arguments, such as `symbols`, `start`, `end`, `sort`, and
`filters`, and each follows one rule whichever dataset takes it. This module holds that rule
once, as user-facing Markdown, so that nothing repeats it: `column_reference.render` prints
every rule once, under its argument's name and anchor, on the index of the dataset reference,
and each dataset page's Arguments table links the rule of each such argument beside the
dataset's own line from its method's docstring. A dataset docstring gives each argument one
line about what is particular to that dataset and links its page.

A rule says what a reader needs to call the method correctly and no more. Edge cases and the
full list of accepted forms stay in the methods' and the public types' docstrings, which
`help()` shows; a rule here names a type, such as `dm.Order` or `dm.Timespan`, and says what
the argument does with it.
"""

from __future__ import annotations

from types import MappingProxyType
from typing import Final

__all__ = ["ARGUMENT_RULES"]

ARGUMENT_RULES: Final = MappingProxyType(
    {
        "symbols": (
            "Each symbol is Massive's ticker, spelled exactly:\n"
            "\n"
            "| Asset class | Ticker |\n"
            "| --- | --- |\n"
            "| Stocks | `AAPL`, `BRK.B` |\n"
            "| Options | `O:SPY271217C00700000`: `O:` and the OCC option symbol |\n"
            "| Indices | `I:SPX` |\n"
            "| Forex | `C:EURUSD` |\n"
            "| Crypto | `X:BTCUSD` |\n"
            "| Futures | `ESZ6` |\n"
            "\n"
            "- Pass one symbol as text, several as a list, or a table with a `Symbol` column.\n"
            "- A live table works as a watchlist. Symbols you add are read, and symbols you "
            "delete stop being read.\n"
            "- A dataset's page says when `dm.ALL` or leaving `symbols` out reads every symbol.\n"
            "- In text or a list, any other spelling, such as `aapl`, raises `ValueError`, "
            "unless the dataset's page says it takes another source's tickers. In a table, that "
            "row is skipped, and `m.problems()` lists it.\n"
            "- To convert another source's tickers, use `dm.canonicalize_symbols` for a table "
            "or `dm.canonical_symbol` for one value. A stock needs the source's convention: "
            '`dm.canonical_symbol("BRK-B", dm.AssetClass.STOCKS, '
            "convention=dm.SymbolConvention.YAHOO)` returns `BRK.B`. A row "
            "that doesn't convert gets a null `Symbol`, which every dataset skips."
        ),
        "start": (
            "The first day or instant of the range. Give `start` and `end` as two dates or two "
            "instants.\n"
            "\n"
            '- A date is text such as `"2025-06-02"`, a Python `date`, or a Deephaven '
            "`LocalDate`. It's the day in the market's time zone: New York for stocks, options, "
            "and indices, and UTC for forex and crypto. From 2026-12-07, a day of a "
            "stock's trades, quotes, intraday bars, or intraday indicators starts at 21:00 New "
            'York time on the evening before. For example, Tuesday `"2026-12-08"` starts at 21:00 '
            "on Monday. For index bars of a day or longer, it's "
            "the Chicago day, since Massive starts those bars at midnight Chicago time. For "
            "futures, it's the trading session that ends that day.\n"
            "- An instant is a Python `datetime` with a time zone, a Deephaven `Instant`, or "
            'Deephaven time text such as `"2025-06-02T09:30 ET"`.\n'
            "- A dataset whose range is a calendar date, such as an ex-dividend date, takes "
            "dates only."
        ),
        "end": (
            "The end of the range, in the same form as `start`. A last day is included, and an "
            "instant the range stops at is excluded. Leave it out for no end. Rows dated "
            "in the future, such as upcoming IPOs, then come back too."
        ),
        "date": "One calendar day, in the same forms as a `start` date.",
        "as_of": (
            "Read the data as it stood on this date. Leave it out for Massive's latest data."
        ),
        "sort": (
            "The field to order the rows by, as Massive names it, such as "
            '`"ex_dividend_date"`. Each dataset\'s page lists the fields it takes.'
        ),
        "order": (
            "The direction of the rows: `dm.Order.ASC` or `dm.Order.DESC`. On a dataset with "
            "`sort`, give the two together."
        ),
        "limit": (
            "The most rows to return. Each dataset's page says whether the limit counts each "
            "symbol's rows or all of them. To keep the latest rows, sort newest first, such as "
            '`sort="ex_dividend_date", order=dm.Order.DESC`.'
        ),
        "filters": (
            "Any other parameter Massive documents for the dataset, as a `dict`. Write each "
            "dot in a name as `_`: Massive's `strike_price.gte` is `strike_price_gte`. Each "
            "dataset's page lists the keys it takes, and any other key raises `ValueError`."
        ),
        "adjusted": (
            "`True`, the default, adjusts prices and volumes for splits. `False` gives them as "
            "traded. Live bars and bars from flat files are always as traded."
        ),
        "timespan": (
            "The unit of each bar, a `dm.Timespan` member such as `dm.Timespan.MINUTE` or "
            "`dm.Timespan.DAY`. `SESSION` bars are futures trading sessions, and a futures "
            "`DAY` bar is one session too. On a bars dataset, "
            "one-second and one-minute bars with `multiplier=1` also stream. Bars of other "
            "lengths are history only."
        ),
        "multiplier": (
            "How many `timespan` units each bar spans, 1 by default. "
            "`timespan=dm.Timespan.MINUTE, multiplier=5` gives five-minute bars."
        ),
        "venues": (
            "The futures exchanges whose flat files `history()` reads, as a set of "
            "`dm.FuturesVenue` members, such as `{dm.FuturesVenue.CME, dm.FuturesVenue.CBOT}`. "
            "Each exchange's file of a day holds every contract it trades, so naming fewer "
            "exchanges downloads less.\n"
            "\n"
            "Massive refuses the files of an exchange your plan doesn't include. `history()` "
            "reads REST instead when REST can serve the read. When it must read flat files "
            "(`dm.ALL`, or `source=dm.HistorySource.FLAT_FILES`):\n"
            "\n"
            "- Left out, the read tries every exchange and skips each one Massive refuses. "
            "`m.problems()` lists each exchange it skipped.\n"
            "- An exchange you name follows the `refused_venues` cause of "
            "[`on_error`](#on_error).\n"
            "- If Massive refuses every exchange, the read fails."
        ),
        "feeds": (
            "The index providers' feeds whose own flat files `history()` reads, as a set of "
            "`dm.IndexFeed` members, such as `{dm.IndexFeed.CBOE_MAIN}`. Massive publishes one "
            "file per feed per day, and one combined file per day that holds every feed. A plan "
            "for one feed includes that feed's files, and a feed's file is smaller.\n"
            "\n"
            "- Left out, a flat-file read takes the combined files.\n"
            "- If you name feeds, `history()` reads only their files, never REST, so it needs your "
            "S3 keys. An index in none of them gets no rows.\n"
            "- Of the index bars, only one-minute and one-day bars have flat files. If you name "
            "feeds, `history()` of any other bars raises `ValueError`.\n"
            "- A feed Massive refuses fails the read.\n"
            "- An index in two of the feeds you name has rows from each. Such indices are rare: "
            "`I:DWCCTR` is in `CME_DOW_JONES` and `NASDAQ_GIDS`.\n"
            "- Streams cover every feed your plan includes, whatever you name.\n"
            "\n"
            "A feed has a file for every weekday since 2023-02-14, market holidays included. A "
            "file has no rows when the feed sent nothing that day. Sundays have files since "
            "2024-08-25, and Saturdays since 2025-01-04. When a feed you name has no file "
            "for a day:\n"
            "\n"
            "| The day | What `history()` does |\n"
            "| --- | --- |\n"
            "| A Sunday before 2024-08-25, or a Saturday before 2025-01-04 | Returns no rows for "
            "it, with no warning. |\n"
            "| Any other day, and the feed has a file later in the range or up to a week after it "
            "| Skips the day for that feed. A warning "
            "in the log names the file. |\n"
            "| Any other day, and the feed has no such file | Fails. The error names the day and "
            "the feed, and says whether to try again later. |\n"
            "\n"
            "[Reads](https://github.com/deephaven-examples/deephaven-massive/blob/main/docs/"
            "troubleshooting.md#read-messages) on the troubleshooting page explains each message.\n"
            "\n"
            "If you leave `feeds` out, a flat-file read works like this:\n"
            "\n"
            "- One-minute and one-day bars have combined files for the same days as the feeds. "
            "A Sunday before 2024-08-25, or a Saturday before 2025-01-04, returns no rows. "
            "`history()` reads any other missing day from REST. The table above applies instead "
            "when you pass `dm.ALL` or `source=dm.HistorySource.FLAT_FILES`.\n"
            "- Index values have no combined files for weekends. Those days return no rows, with "
            "no warning. A missing weekday follows the table above."
        ),
        "on_error": (
            "A `dm.ErrorPolicy` that sets what each kind of problem does in this call, such as "
            "`dm.ErrorPolicy(noncanonical_symbols=dm.OnError.RAISE)`. A problem is one bad "
            "symbol, row, file line, or refused futures exchange. Each kind is a cause. "
            "Each cause the policy leaves unset follows the session's `MassiveConfig.on_error`, "
            "then `dm.ErrorPolicy.DEFAULTS`. By default every cause logs, but `refused_venues` "
            "raises. `help(dm.ErrorPolicy)` lists the causes. "
            "[Bad symbols and rows]("
            "https://github.com/deephaven-examples/deephaven-massive/blob/main/docs/configuration.md#on-error"
            ") says what each value does."
        ),
    }
)
"""The shared rule of each argument, by its name in the dataset methods' signatures.

Each value is Markdown for the index to print under the argument's heading: paragraphs, then
any bullet list or table, separated by blank lines, with no heading of its own and no trailing
whitespace. An argument missing here, such as `underlying`, has only its dataset's own line.
"""
