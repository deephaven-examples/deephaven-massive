# Troubleshooting

Find the message or symptom you see in the [tables of errors and symptoms](#error-messages),
and follow its fix. A table that looks wrong with no message: [`m.problems()`](#problems) says
why. If nothing matches, [turn on the debug log](#the-log) and [report a bug](#report-a-bug).

<a id="error-messages"></a>

## Find your error or symptom

A `...` in a message stands for more words in the text you see.

<a id="setup-messages"></a>

### Setup

| You see | Why | What to do |
|---|---|---|
| `command not found` for `deephaven` | The terminal hasn't activated the virtual environment. | Run `source ~/dh-massive/bin/activate`, then start the server again. |
| The server stops at startup with an error about Java | Java 17 or later isn't installed, or `JAVA_HOME` isn't set. | Install Java 17 or later and set `JAVA_HOME`, as the prerequisites of Deephaven's [pip install guide](https://deephaven.io/core/docs/getting-started/pip-install/) say. |
| `AuthenticationError: No Massive API key is set. ...` | The server's terminal doesn't have `MASSIVE_API_KEY`. | Add the key to your shell's startup file, as [Set your API keys](../README.md#set-your-api-keys) shows. Then restart the server, as [Start the server](../README.md#start-the-server) shows. |
| `RuntimeError: The Deephaven Server has not been initialized` | The code imported the library in plain Python, without a Deephaven server. | Run it in the console of the Deephaven IDE. In a Python program, start a Deephaven server before the import, as Deephaven's [pip install guide](https://deephaven.io/core/docs/getting-started/pip-install/) shows. |

<a id="read-messages"></a>

### Reads

A read is a call to `fetch()` or `history()`. By default it runs in the background, and its
`State` in [`m.streams()`](#diagnostics) says how it went. Massive's error then fails its table
and shows in `Error` in `m.streams()`. With `wait=True`, the call raises it instead.

| You see | Why | What to do |
|---|---|---|
| A symbol that used to trade has no rows | The company changed its ticker. | Find the company's `CompositeFigi` with `m.reference.ticker_details("FB", as_of="2021-06-01").fetch()`, then list its changes with `m.reference.ticker_events(<that FIGI>).fetch()`. |
| A symbol gets no rows, and the log names `unavailable_symbols` | Massive doesn't serve that ticker. | Look it up in Massive's lists: `m.reference.tickers()`, `m.options.contracts()`, or `m.futures.contracts()`. |
| `... Your plan doesn't include this data timeframe ...` | You asked for data more recent than your plan covers. | End the range earlier. The Plans table on the dataset's [reference page](datasets/README.md) shows how recent each plan's data is. |
| `EntitlementError: ...: Massive refused this read for ...`, with no mention of a data timeframe | Your plan doesn't include the dataset. Partner data, such as Benzinga's transcripts, comes on plans of its own. | Find a plan that includes it under Plans on the dataset's [reference page](datasets/README.md). |
| `EntitlementError: futures.trades: Massive refused the flat files of NYMEX. ...` | You named an exchange in `venues` whose flat files Massive refuses for your key. | Leave the refused exchange, such as `dm.FuturesVenue.NYMEX`, out of `venues`. To skip every refused exchange instead of failing, pass `on_error=dm.ErrorPolicy(refused_venues=dm.OnError.LOG)` ([`on_error.refused_venues`](configuration.md#setting-on_error.refused_venues)). |
| `EntitlementError: ...: Massive refused the flat files of every venue the read asked for, ...` | Massive refused the flat files of every exchange the read asked for, usually because your plan includes none of them. | To read from REST instead, pass `source=dm.HistorySource.REST` and contract tickers such as `ESH5` in place of `dm.ALL`. The Plans table on each futures page of the [dataset reference](datasets/README.md) shows what your plan includes. |
| `ValueError: ... history has no source. Flat files cannot serve it, since no S3 credentials are set. ...` | Only flat files can serve this read, and they need your S3 keys. | Set `MASSIVE_S3_ACCESS_KEY_ID` and `MASSIVE_S3_SECRET_ACCESS_KEY` in your shell's startup file ([environment variables](../README.md#environment-variables)). Then restart the server, as [Start the server](../README.md#start-the-server) shows. |
| `AuthenticationError: ...: Massive rejected the flat-file credentials. ...` | Massive doesn't accept the S3 keys you set. | Copy the S3 access key and secret from Massive's dashboard into `MASSIVE_S3_ACCESS_KEY_ID` and `MASSIVE_S3_SECRET_ACCESS_KEY`. Then restart the server, as [Start the server](../README.md#start-the-server) shows. |
| `EntitlementError: indices...: Massive refused its flat files. ...` | Your plan doesn't include Massive's combined files, which hold every index feed. | If your plan includes some feeds, name them, such as `feeds={dm.IndexFeed.CBOE_MAIN}`, in [`feeds`](datasets/README.md#feeds). If it includes no flat files, read bars from REST: pass `source=dm.HistorySource.REST` and the symbols you need. |
| `EntitlementError: indices...: Massive refused the flat files of CBOE_FTSE. ...` | You named an index feed in `feeds` whose flat files Massive refuses for your key. | Name in `feeds` only the feeds your plan includes. The Plans tables of [index values](datasets/indices.values.md#plans) and [index bars](datasets/indices.bars.md#plans) list each plan's feeds. |
| `ValueError: ... flat files hold only 1-minute and 1-day bars. ... Leave feeds out ...` | You named `feeds` for other bars, such as hourly ones. | Leave `feeds` out, and name the symbols you need instead of passing `dm.ALL`. |
| `ValueError: feeds names flat files, and REST can't limit its rows to a feed. ...` | You named `feeds` and passed `source=dm.HistorySource.REST`. | For one-minute or one-day bars, leave `source` out to read the feeds' files. For other bars, leave `feeds` out. |
| `MassiveError: ...: Massive has not published the flat file for 2026-12-29 ... yet. ...` | Massive publishes a day's flat files the next day, usually by about 11:00 New York time. | Give an `end` before the day the message names. |
| `MassiveError: ...: Massive has no flat file for 2026-12-01 ..., nor for any later day ...` | Massive has no file for the days the message names, nor for the week after the range. | Leave those days out of the range. If the message offers `source=dm.HistorySource.REST`, pass it to read them from REST. |
| A day is missing from a `history()`, and the log says `Massive has no flat file ..., so the read skips ...` | A later day's file exists, so the library took the day for a market holiday. | If the market was open that day, read it from REST: pass `source=dm.HistorySource.REST` and the symbols you need, without `feeds`. This works only if the dataset's page lists REST under "Read from". |
| `... object has no attribute 'history'` | The dataset reads what Massive has now, so its query has `fetch()` and `poll()` instead. | Call `fetch()`. To limit the range, pass `start` and `end` to the dataset method if it takes them, such as `m.stocks.dividends("AAPL", start="2024-01-01", end="2024-12-31").fetch()`. |
| `... object has no attribute 'fetch'` | The dataset streams or reads a past range, so its query has no `fetch()`. | Call `history(start, end)` for a range. For each symbol's latest row, call the dataset's latest-value method, such as `m.stocks.last_trade(...)`. `dm.datasets()` lists each dataset's methods. |
| A read is slow | Massive limits the subscription's requests per minute, and the read waits between them. | Read fewer symbols. Set your subscription's limit in [`rest_requests_per_minute`](configuration.md#setting-rest_requests_per_minute), and reads keep to it from the start. `m.rate_limits()` shows each limit. |
| A `history()` is slow, and `Transport` in its `m.streams()` row says `flat files` | Each flat file holds a whole day of data, and `history()` downloads all of it, however few symbols or short a range you ask for. | Read fewer days. For a few symbols, pass `source=dm.HistorySource.REST` if the dataset's page lists REST under "Read from". |
| A stock row from 21:00 to midnight New York time has the next day's `Date` | From 2026-12-07 a stock trading day starts at 21:00 New York time on the evening before, when the overnight session opens. The exchanges and Massive count the evening's trades in the next day, and so does the library. | To read a calendar day, pass times instead of dates: `start="2026-12-07T00:00 ET"`, `end="2026-12-08T00:00 ET"`. In a table you already have, filter on `Timestamp`, or on `TimestampStart` for bars and indicators. |
| A stock's bars of several days are missing or their read fails, and the log says `... Massive counts bars of ... days from the first trading day of the range, and no bar shows which day that was ...` | The stock didn't trade at the start of the range, such as on a market holiday. The library then can't tell which days its bars cover. | Start the range on a day when every stock you read traded. |
| Bars or indicator values of a day or longer are missing or their read fails, and the log says `... so the library cannot tell which day this one covers and withholds it. ...` | Massive marked the bar's start with a time or day the library doesn't expect. | Report it as a [bug](#report-a-bug) with the whole message. |
| Prices jump at a stock split | Live bars, flat files, and bars read with `adjusted=False` are as traded. | Read bars with `history()` and leave `adjusted` at `True`, the default, for split-adjusted prices. The [stock bars page](datasets/stocks.bars.md#arguments) explains `adjusted`. |

<a id="live-table-messages"></a>

### Live tables

[`m.problems()`](#problems) lists what's wrong with a live table while it runs. If the table
failed, `Error` in its `m.streams()` row says why.

| You see | Why | What to do |
|---|---|---|
| A stock table stays empty | No stock trades while the market is closed. | Check whether the market is open with `m.reference.market_status().fetch()`. |
| Live tables stop updating while a console command runs | Deephaven updates no live table until the command ends. | Keep console commands short. |
| `AuthenticationError` from a live table that mentions WebSocket streams | Massive gives this answer for a wrong key. It may also give it for a plan that doesn't stream this asset class. | Run `m.reference.market_status().fetch()` with the same key. If it fails too, check `MASSIVE_API_KEY`. If it works, your plan may not stream this data: read it with `history()`, or poll a latest-value method, such as `m.stocks.last_trade(...)`. |
| A watchlist row never appears, and `m.problems()` names its value | The value isn't Massive's exact ticker, so the table skips the row. | Fix or delete the row. [`symbols`](datasets/README.md#symbols) shows Massive's spelling for each asset class. |
| A row of a table you converted never appears | `dm.canonicalize_symbols` couldn't convert it, so its `Symbol` is null, and every dataset skips the row. | Fix the rows in the table you started from. `.where("isNull(Symbol)")` on the converted table lists them. [Symbols from another source](../README.md#convert-symbols) shows the conversion. |
| `Another connection with this API key took the WebSocket connection ...` | Massive allows your account one connection per asset class, and a newer connection with your key took this one's place. It came from another program, or from a session on this server with different streaming settings. | Stop the other program, or give both sessions the same `MassiveConfig`. Then run the line that made the table again. To take the connection back automatically, see [`connection_taken`](configuration.md#setting-connection_taken). |
| `... options.flex_trades streams only in real time. ...` or `... options.admin_messages streams only in real time. ...` | Your plan may not include the stream. Or `delayed_subscriptions` lists `options`, so the table used Massive's delayed feed, which doesn't carry it. | Check the Plans table on the page the message links. If your plan includes the stream, remove `options` from [`delayed_subscriptions`](configuration.md#setting-delayed_subscriptions), then open a new session and make the table again. |
| `ValueError: ...poll() needs a start or a limit. ...` | The dataset is a feed, such as news, filings, or live transcripts. Without a `start` or a `limit`, each poll would read everything Massive keeps. | Pass `start` or `limit` to the dataset method, such as `m.partners.benzinga.live_transcripts(limit=100).poll(5)`. With `limit`, don't sort in ascending order, or new rows never arrive. |
| `... longer than max_outage= ...` or `... reaching max_outage= ...` | The table had no data, or its polls kept failing or kept getting only rows the library can't read, for `max_outage` seconds. The default is 300. The message says what the table waited for. | To allow longer outages, raise [`max_outage`](configuration.md#setting-max_outage). Then run the line that made the table again. |
| `... as long as max_outage= ... allows ...` in `Error` of `m.symbol_reads()` (a watchlist), or in `Detail` of `m.problems()` (a `poll()`) | A symbol's reads kept failing with a temporary error, such as a rate limit, for `max_outage` seconds, or Massive kept answering it with an `error` code its documentation doesn't list. In a `poll()`, the cause can also be that the library could read none of the rows Massive sent for it, for as long. The latest error, quoted in the message, says which. | Delete the symbol's row from the watchlist and add it back to read it again. For symbols in code, call `poll()` again. To keep trying longer, raise [`max_outage`](configuration.md#setting-max_outage). |
| `... more would pass the ... MB the library keeps for one connection ...` | Deephaven fell behind the stream, or stopped while a console command ran. The waiting rows reached the library's 1,024 MB limit for one connection, so every live table on that connection stopped. | Keep console commands short, and stream fewer symbols. Then run the line that made the table again. |
| `... streamed futures rows ... waited for their trading sessions, past the ... MB the library keeps for one connection ...` | Massive's futures schedules or contracts were slow or out of reach. The futures rows waiting on the connection reached its 1,024 MB limit, so the table holding the most stopped. | Run the line that made the table again. `m.problems()` lists the waiting rows under `undated_rows`. |
| `... with HTTP 429 ... The next request goes at ... UTC, past ...` in a table's `Error` or in a `Detail` of `m.problems()` | Massive paused your requests for longer than the read waits. A live table waits `max_outage`. The usual cause is another program using the same Massive account. | Stop the other program. If the table failed, run the line that made it again. A `poll()` table that is still `RUNNING` tries again at its next poll. To keep your requests under the limit, set [`rest_requests_per_minute`](configuration.md#setting-rest_requests_per_minute). |
| `... Can not listen to failed table ...` | You built a table on a live table that failed or whose session was closed. | Make the live table again, or build on a static copy from `table.snapshot()`. |
| `'HistoryQuery' object has no attribute ...`, such as `'last_by'` | Massive streams only 1-second and 1-minute bars at `multiplier=1`. For any other bars, `bars()` returns a `HistoryQuery`, which has no stream methods. | Pass `dm.Timespan.SECOND` or `dm.Timespan.MINUTE` with `multiplier` at 1. To read any other bars, call `history(start, end)`. |
| mypy or pyright says `HistoryQuery` has no attribute `last_by` on 1-second or 1-minute bars | A `bars()` result can be a `StreamHistoryQuery` or a `HistoryQuery`, so a type checker allows its stream methods only after your code checks the class. | Keep the query in a variable, such as `minute`, and check it with `assert isinstance(minute, StreamHistoryQuery)` before the stream method. `StreamHistoryQuery` imports from `deephaven_massive.queries`. |
| Memory keeps growing | An `append_only()` table keeps every row. | Keep the last rows with `ring(n)`, or each symbol's latest row with `last_by()`. |
| A table keeps updating after you delete its variable | A panel or a table made from it still uses it, or Python hasn't garbage-collected it yet. | Close its panels and delete the tables made from it. Before you delete a live table's variable, call `m.release(table)`, as [Stopping live tables](../README.md#stop-live-tables) shows, so it stops without waiting for Python. |

<a id="underlyings-in-another-spelling"></a>

### Tickers from another source

| You see | Why | What to do |
|---|---|---|
| `The symbol table has no Symbol column. ...` | A table of tickers must hold them in a column named `Symbol`. | Rename your column, such as `t.rename_columns("Symbol = Ticker")`. |
| `A table of underlyings holds ..., which is not a stock or index ticker ...` | A row isn't Massive's stock or index ticker, such as Yahoo's `BRK-B`. | Fix or delete the row. To convert another source's tickers, use `dm.canonicalize_symbols`, passing the source as `convention=`: `dm.SymbolConvention.YAHOO`, `NASDAQ`, or `CMS`. [Symbols from another source](../README.md#convert-symbols) shows the conversion. |

A table you pass as `underlying=` to `m.options.chain` or `m.options.contracts` may mix stocks
and indices. Converting it with `dm.AssetClass.STOCKS` makes an index ticker such as `I:SPX`
null, so convert only the stock rows and keep the index rows as they are. Replace the `t` line with
your table:

```python
from deephaven import merge, new_table
import deephaven_massive as dm

t = new_table({"Symbol": ["BRK-B", "AAPL", "I:SPX"]})
stocks = dm.canonicalize_symbols(
    t.where("isNull(Symbol) || !Symbol.startsWith(`I:`)"),
    dm.AssetClass.STOCKS,
    convention=dm.SymbolConvention.YAHOO,
)
underlying = merge([stocks, t.where("!isNull(Symbol) && Symbol.startsWith(`I:`)")])
```

`underlying` holds `BRK.B`, `AAPL`, and `I:SPX`, ready for
`m.options.chain(underlying=underlying)`.

<a id="problems"></a>

## Read the problems table

`m.problems()` is a live table with one row for each problem of the session and its tables.
Some problems happen once, such as a row left out. Others last, such as an outage. A lasting
problem has a `SpanStart`. Its `EndedAt` is null until it clears. Valid data has no row: a null
Massive sent, or a symbol with no rows in the range, is not a problem.

A problem that happens again adds to its row: `Rows` and `Occurrences` grow.

`m` is the session whose tables you're checking:

```python session
problems = m.problems()
lasting = problems.where("!isNull(SpanStart) && isNull(EndedAt)")
```

`lasting` holds the problems that haven't cleared.

To see which tables have problems, count them beside each table's row of `m.streams()`:

```python continues
per_table = m.streams().natural_join(problems.count_by("Problems", "StreamId"), "StreamId")
```

`Cause` says why, and [Problem causes](#problem-causes) says what to do about each.

<a id="diagnostics"></a>

## Read the diagnostics tables

Five live tables show what a session is doing. Call each on the session whose tables you're
checking:

| Table | One row for each | Look here when |
|---|---|---|
| `m.problems()` | Problem of the session or its tables, as [Read the problems table](#problems) describes | A table looks wrong |
| `m.streams()` | Live table, and each `fetch()` or `history()` that runs in the background or follows a watchlist | A table failed or stays empty |
| `m.connections()` | Streaming connection, and a `REST` row for each kind of data, saying whether it's real-time or delayed | A stream gets no data |
| `m.rate_limits()` | Massive subscription, with its rate-limit state | A read is slow |
| `m.symbol_reads()` | Symbol of a watchlist read with `history()` or `fetch()` | A watchlist symbol has no rows |

To see a table's state, read `m.streams()`:

```python session
streams = m.streams()
```

`streams` has a row for each live table and background read. `State` is `RUNNING` while a
table delivers rows. `help(m.streams)` describes every column.

Act on these states:

| Table | `State` | Why | What to do |
|---|---|---|---|
| `m.streams()` | `LOADING` | A read's rows are on their way. | Wait. A watchlist read turns `RUNNING` once each symbol has been read. `m.symbol_reads()` shows each symbol's result. |
| `m.streams()` | `DONE` | The read finished. With no rows, Massive had none for it. | Nothing, unless you expected rows. Then check the range, and look the symbol up in Massive's lists, such as `m.reference.tickers()`. |
| `m.streams()` | `FAILED` | The table stopped, and `Error` says why. | Fix what `Error` names, then run the line that made the table again. |
| `m.connections()` | `WAITING` | The library hasn't connected: no live table on this connection has a symbol it can stream yet. | Add a symbol to your watchlist. If it already has symbols, find them in `m.problems()`, whose `Cause` says why each is skipped. |
| `m.connections()` | `WAITING_SLOT` | Massive refused this connection at login: your account has no free connection for this asset class. | Stop any other program that uses your key. The library keeps trying, and its live tables fail after `max_outage`. |
| `m.symbol_reads()` | `FAILED` | The symbol's read failed, and `Error` says why. | Fix what `Error` names, then delete the symbol's row from the watchlist and add it back. |

`LastError` in `m.connections()` shows a connection's latest error.

<a id="handle-errors"></a>

## Handle errors in code

In a program, read with `wait=True`, so that Massive's errors raise in the call instead of
failing the table. `dm.MassiveError` covers every error Massive reports and every failure
inside a method of a query, such as `fetch()` or `last_by()`. A wrong argument raises
`TypeError` or `ValueError` at the call. Branch on these attributes of a `dm.MassiveError`,
never on its message:

| Attribute | What it says |
|---|---|
| `is_retryable` | `True` when the same call may succeed later, such as after a rate limit (HTTP 429), a failure on Massive's side (HTTP 500, 502, 503, or 504), a connection that kept failing, or a flat file Massive has not published yet. |
| `is_bug` | `True` for a defect: a bug in the library, or a problem the library caught in your code, such as a watchlist table that failed. The message says how to report the bug, or how to fix your code. |
| `source` | What stopped the call, as a `dm.ErrorSource`: `MASSIVE` (Massive refused or failed), `NETWORK` (no answer came, such as from a connection that kept failing), `USER` (your code or settings), or `LIBRARY` (a library bug). Later versions may add sources, so handle values you don't know. |
| `status` | The HTTP status of the answer, such as Massive's 404 or a proxy's 407, or `None` when there was none. |

A program opens its own session. This example reads Apple's dividends, up to three times, a
minute apart:

```python
import time

import deephaven_massive as dm

m = dm.MassiveSession()
for attempt in range(3):
    try:
        dividends = m.stocks.dividends("AAPL").fetch(wait=True)
        break
    except dm.MassiveError as e:
        if e.is_bug:
            print(f"Report or fix this: {e}")
        if not e.is_retryable or attempt == 2:
            raise
        time.sleep(60)
```

The library has already retried a rate-limit error, a server failure, or a connection that kept
failing by the time it raises one. Wait before you call again.

After `m.close()`, every query method and diagnostics table raises `dm.SessionClosedError`.
Create a new session to read again.

In a `fetch()`, `history()`, `poll()`, or stream of several symbols, one failed symbol raises
nothing by default. [Symbols that fail](configuration.md#failed-symbols) says what happens to
it. [Problems that fail the whole table](configuration.md#read-failures) lists the cases where the whole table fails instead.

<a id="the-log"></a>

## Turn on the debug log

By default, the library's warnings and errors appear in the server's terminal and in the
Deephaven IDE's **Log** panel. The debug log adds INFO and DEBUG lines:

| Level | What it means |
|---|---|
| ERROR | A defect in your code or input, or a bug in the library. A library bug's message says `This is a bug in deephaven-massive.` |
| WARNING | A live table may be stale or wrong, or something needs your action. With the debug log on, an INFO line says when it recovers. |
| INFO | A decision the library made, or its progress. |
| DEBUG | The details of a decision, such as each request sent. |

To record what the library does while some code runs, turn the debug log on before the code and
off after it, in the console where the problem happened:

```python
import deephaven_massive as dm

dm.enable_debug_logging()
# Run the code that failed here.
dm.disable_debug_logging()
```

The server's terminal and the **Log** panel then show the settings of each session the code
makes, each request it sends, and what comes back. To write the lines to a file for a bug
report, pass its path, as in `dm.enable_debug_logging("/tmp/massive.log")`.

To log from the first session on, set `DEEPHAVEN_MASSIVE_LOG` or `DEEPHAVEN_MASSIVE_LOG_FILE`,
as [Environment variables](../README.md#environment-variables) describes.

<a id="report-a-bug"></a>

## Report a bug

Open an [issue](https://github.com/deephaven-examples/deephaven-massive/issues) with:

1. What you ran, and what you expected.
2. The debug log, saved to a file as [Turn on the debug log](#the-log) shows. The log never
   holds your API key or S3 secret.
3. The five diagnostics tables of the session that failed, printed right after the failure and before you close the session.

This function prints them. Paste it into the console where the failure happened, then call it
with that session, such as `print_diagnostics(m)`:

```python
def print_diagnostics(session):
    for table in (
        session.problems(),
        session.streams(),
        session.connections(),
        session.rate_limits(),
        session.symbol_reads(),
    ):
        print(table.to_string(num_rows=1000))
```

<a id="problem-causes"></a>

## Problem causes

Each row of `m.problems()` says what happened in these columns:

| Column | What it holds |
|---|---|
| `StreamId` | The table's row in `m.streams()`, or the id of a `wait=True` call. Null for a rate-limit pause. |
| `Query` | The call that made the table. |
| `Dataset` | The table's dataset. |
| `Symbol` | The symbol the problem concerns, when it concerns one. |
| `Field` | The column, flat file, rate-limit `Bucket` in `m.rate_limits()`, or futures exchange the problem concerns, if any. `Cause` says which. |
| `Cause` | Why. Each cause has a row of its own in the causes table. |
| `Action` | What the library did. |
| `Source` | Whose problem it is: `massive`, `user` for your input, or `library`. |
| `Policy` | The [`on_error`](configuration.md#on-error) setting that applied: `log`, `ignore`, or `raise`. Null for a cause with no setting. |
| `FirstSeen`, `LastSeen` | When the problem first and last happened. |
| `SpanStart`, `EndedAt` | When a lasting problem began and cleared. |
| `Rows`, `Occurrences` | How many rows it covers, and how many times it happened. |
| `Detail` | What happened, with the value, Massive's answer, or the reason. |

`Action` is one of:

| `Action` | What the library did |
|---|---|
| `WITHHELD` | It left out rows of Massive's data. |
| `SKIPPED` | It left out a symbol, an exchange, or a file line, and read the rest. |
| `GAP` | Rows may be missing. |
| `DELAYED` | Rows come late. |
| `FAILED` | A read or a table failed. |
| `PUBLISHED` | It published the rows but left out a field Massive's documentation doesn't list. |
| `OVERFLOW` | There were too many different problems to list each one. This row counts the rest. |

Each cause, and what to do about it:

<!-- The causes below are generated from problem_events.CAUSES by scripts/render_reference.py. Edit the causes, not this part of the page. -->

| `Cause` | `Source` | `Action` | Lasts | What happened | What to do |
|---|---|---|---|---|---|
| `noncanonical_symbols` | `user` | `SKIPPED` | yes | A value in a table you pass isn't Massive's exact ticker, so its row is skipped. A value `dm.canonicalize_symbols` couldn't convert is skipped too. | Fix or delete the row. Massive's lists, such as `m.reference.tickers()`, show its spelling. |
| `unreadable_symbols` | `massive` | `WITHHELD` | no | Massive sent a row whose symbol the library can't read as Massive's ticker. The row is left out. | `Detail` gives what Massive sent and why, for a report to Massive. To quiet it or fail the table, set `unreadable_symbols` in [`on_error`](configuration.md#on-error). |
| `unavailable_symbols` | `massive` | `SKIPPED` | no | Massive has no data for the symbol. `Detail` gives its answer. | Look the symbol up in Massive's lists, such as `m.reference.tickers()`. |
| `refused_symbols` | `massive` | `SKIPPED` | yes | Massive refused the symbol, usually because your plan doesn't serve it. `Detail` gives Massive's answer. | Remove the symbol. If you expect Massive to serve it, ask Massive why it refused, quoting `Detail`. |
| `undocumented_errors` | `massive` | `SKIPPED` | yes | Massive answered the symbol with an `error` code its documentation doesn't list, so the library can't say what it means. `Detail` quotes Massive's code and message. A `poll()` or a watchlist reads the symbol again until the answer has lasted `max_outage`. | Ask Massive what the code means, quoting `Detail`. Remove the symbol if Massive keeps sending it. |
| `unrequested_symbols` | `massive` | `WITHHELD` | no | Massive answered a call's request with a row of a symbol the call didn't ask for. The row is left out. | To read that symbol, name it in the call or add it to the watchlist. To quiet it or fail the table, set `unrequested_symbols` in [`on_error`](configuration.md#on-error). |
| `unreadable_keys` | `massive` | `WITHHELD` | no | Massive sent a row whose symbol, time, or other key the library can't read. The row is left out. | `Detail` gives what Massive sent and why, for a report to Massive. To quiet it or fail the table, set `unreadable_keys` in [`on_error`](configuration.md#on-error). |
| `unconvertible_values` | `massive` | `WITHHELD` | no | Massive sent a row with a value the library can't read as its column's type. The row is left out. | `Detail` gives what Massive sent and why, for a report to Massive. If `Detail` says no bar shows the first trading day of the range, don't report it. Start the range on a day the stock traded. To quiet it or fail the table, set `unconvertible_values` in [`on_error`](configuration.md#on-error). |
| `malformed_rows` | `massive` | `SKIPPED` | no | A line of a flat file isn't a row the library can read. The line is left out. | `Detail` names the file and its first such line, for a report to Massive. To quiet it or fail the read, set `malformed_rows` in [`on_error`](configuration.md#on-error). |
| `refused_venues` | `massive` | `SKIPPED` | no | Massive refused the flat files of a futures exchange the call read (HTTP 403). | Name in `venues` only the exchanges your plan includes. |
| `unlisted_contracts` | `massive` | `WITHHELD` | no | Massive streamed rows of a futures contract missing from its snapshot and contracts list for 30 minutes. The library can't date them, so it leaves them out. | Look the contract up with `m.futures.contracts()`. If Massive lists it, report a [bug](#report-a-bug) with the row's `Detail`. |
| `unscheduled_products` | `massive` | `WITHHELD` | no | Massive's futures schedules give no trading session for rows it streamed, so the library can't date them. The rows are left out. | Report it as a [bug](#report-a-bug) with the row's `Detail`, so it can go to Massive. |
| `undated_rows` | `library` | `DELAYED` | yes | A futures contract's rows have waited over 15 seconds for its trading session from Massive's schedules. They publish, dated, once it loads. | Nothing, unless it lasts. The table fails once the wait passes [`max_outage`](configuration.md#setting-max_outage). |
| `stale_symbol_data` | `library` | `GAP` | yes | The last 100 rows of a symbol were all left out, so its latest values may be stale. It ends when a row of the symbol is published. | The symbol's `WITHHELD` rows in this table say why its rows were left out. Do what their cause says. |
| `schema_drift` | `massive` | `PUBLISHED` | no | Massive sent a field its documentation lacks. The rows are published without it. | Report it as a [bug](#report-a-bug), so the library can add the field. The rows are fine. |
| `outage` | `library` | `GAP` | yes | The connection was down, so rows may be missing. | Nothing. The library reconnects, and the table fails only after [`max_outage`](configuration.md#setting-max_outage). If `Detail` says another program took the connection, see [Live tables](#live-table-messages). |
| `quiet_feed` | `massive` | `DELAYED` | yes | The connection received nothing for a while during trading hours. | Nothing, unless it lasts. `m.connections()` shows the connection. |
| `options_cap` | `massive` | `DELAYED` | yes | The table has more contracts than Massive's cap of 1,000 per connection, counting a contract's trades and quotes as two. The contracts past the cap wait, and `Rows` counts them. | Pass fewer contracts. The waiting ones subscribe as others leave. |
| `unacknowledged_topics` | `massive` | `DELAYED` | yes | Massive has not confirmed some of the table's subscriptions, so the library keeps sending them. | Nothing, unless it lasts. Then report a [bug](#report-a-bug) with the row's `Detail`. |
| `rate_limited` | `massive` | `DELAYED` | yes | Massive refused a request for coming too fast (HTTP 429), so the requests of that Massive subscription wait until the pause ends. | Nothing: the requests go on after the pause. `m.rate_limits()` shows it. |
| `poll_cycle_failed` | `library` | `GAP` | yes | `poll()` cycles failed, or the library could read none of their rows, so rows may be missing. It ends with the next good cycle. | Fix what `Detail` names. The poll keeps trying, and the table fails once its cycles have failed for [`max_outage`](configuration.md#setting-max_outage). |
| `poll_cycle_late` | `library` | `DELAYED` | yes | `poll()` cycles take longer than the interval, so the table updates late. | Poll fewer symbols, or pass `poll()` a longer interval. |
| `symbol_read_retrying` | `library` | `DELAYED` | yes | A symbol's read failed with a temporary error, so the library tries it again. A `poll()` also tries again a symbol whose rows it could read none of. | Nothing, unless it lasts. Then fix what `Detail` names. |
| `symbol_read_failed` | `library` | `FAILED` | yes | A symbol's read failed and won't be tried again. | Fix what `Detail` names. Then delete the symbol's row and add it back, or call the method again. |
| `stream_failed` | `library` | `FAILED` | no | The table failed. `Detail` and its `Error` in `m.streams()` say why. | Fix what `Detail` names. Then run the line that made the table again. |

<!-- End of the generated causes. -->
