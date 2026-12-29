> For the full documentation index, see: https://massive.com/docs/llms.txt

# WEBSOCKET
## Options

### Flex Trades

## Connection

| Feed | URL |
| --- | --- |
| Real-Time | `wss://socket.massive.com/options` |

Connect to the URL for the feed that your plan includes. See the plan table below.

## Authentication

After you connect, send your API key in an `auth` message:

```json
{"action":"auth","params":"YOUR_API_KEY"}
```

The server replies with `[{"ev":"status","status":"auth_success","message":"authenticated"}]`. Send subscribe messages only after this reply.

## Subscription

The channel prefix for this feed is `FT`. To subscribe, send `FT.` followed by a value of the `ticker` parameter:

```json
{"action":"subscribe","params":"FT.*"}
```

Separate more than one subscription with commas, for example `FT.<value1>,FT.<value2>`.
The `FT.*` value subscribes to all `ticker` values.

**Description:**

Stream real-time Flex (Flexible Exchange) option trades via WebSocket, parsed from the OPRA administrative feed into structured records. Subscribe with `FT.*` to receive Flex trades for all underlyings, or `FT.{underlying_ticker}` for a single underlying (e.g., `FT.SPY`).

Flex options are customized, exchange-traded options contracts that let counterparties negotiate non-standard terms — such as the strike price, expiration date, exercise style, and settlement type — beyond what standard listed options offer. Each Flex print arrives as a single record, with the legs of a multi-leg package sharing a package header. Package legs are linked by order and timing, since the exchange does not name the package in the leg text.

For a delta-adjusted trade, the price on the intraday print is provisional. The final premium arrives after the close on a separate ADJ record, in `fp`, and its `aid` matches the intraday print's `i`. `fp` is omitted when the result is not a real premium (see the field description).

The feed is keyed by underlying ticker, so a package header whose legs span several underlyings reaches `FT.*` only.

## Query Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `ticker` | string | Yes | Specify an underlying ticker or use * to subscribe to FLEX trades for all underlyings. To subscribe to more than one underlying, send a comma separated list with the channel prefix on each entry, for example `FT.SPY,FT.XSP`. A package header whose legs span several underlyings has no single underlying key and is delivered on the * subscription only.  |

## Response Attributes

| Field | Type | Description |
| --- | --- | --- |
| `ev` | enum: FT | The event type. |
| `i` | string | The unique identifier for this print, composed of the SIP timestamp and the sequence number. Matches the id of the admin message it was parsed from. |
| `t` | integer | The SIP timestamp in Unix nanoseconds. |
| `q` | integer | The sequence number represents the sequence in which events happened. These are increasing and unique, but will not always be sequential (e.g., 1, 2, 6, 9, 10, 11). |
| `x` | integer | The exchange ID. See <a target="_blank" href="https://massive.com/docs/rest/options/market-operations/exchanges" alt="Exchanges">Exchanges</a> for Massive's mapping of exchange IDs. |
| `sym` | string | The underlying symbol as printed by the exchange. |
| `mt` | string | Whether the print reports a trade or cancels one. Possible values: last_sale, cancel. |
| `rec` | string | The record's role in a Flex print. Possible values: single_leg (a standalone Flex trade), package (the header of a multi-leg package, carrying the net package price), package_leg (one Flex leg of a package). |
| `k` | number | The strike price, in dollars, or in percent of the underlying close when pf is percent. Omitted on package headers. |
| `ct` | string | Possible values: call, put. Omitted on package headers. |
| `exp` | string | The contract expiration date (formatted as YYYY-MM-DD). Omitted on package headers. |
| `st` | string | Possible values: am, pm. Omitted on a package header whose legs mix settlements. |
| `es` | string | Possible values: american, european. Omitted on a package header whose legs mix exercise styles. |
| `s` | integer | The number of contracts. On a package header, the package quantity; a leg's size may differ from it in ratio packages. |
| `p` | number | The premium as printed. On a package header, the net package price, which may be negative. |
| `pf` | string | How p and k are expressed. Possible values: dollars, percent (of the underlying's closing value). Omitted on package headers. |
| `cs` | string | The OCC clearing symbol as printed (e.g., 4SPY). Omitted on package headers. |
| `pty` | string | Possible values: standard, delta_adjusted_initial (an intraday DAC print), delta_adjusted_final (the after-close ADJ print of a DAC trade), percent_adjusted (the after-close ADJ% print of a percent trade). Omitted on package headers. |
| `d` | number | The delta of a DAC or ADJ print. |
| `rp` | number | The underlying reference price of a DAC or ADJ print. |
| `cp` | number | The underlying closing price on an ADJ or ADJ% print. |
| `fp` | number | The final dollar premium of an ADJ or ADJ% print: p + (cp - rp) * d for ADJ, the printed dollar price for ADJ%. Omitted when the per-leg result is not a real premium — on legs of a package that shares one delta across every leg, and when the result is negative. |
| `dk` | number | The strike price converted to dollars on an ADJ% print. |
| `lc` | integer | The total number of legs in the package, including standard (listed) option and equity legs that are not printed as Flex text. Set on package headers and legs. |
| `slc` | integer | The number of package legs that are standard (listed) options, reported as regular trades rather than Flex prints. Set on package headers only. |
| `elc` | integer | The number of package legs that are stock trades, not reported as Flex prints. Set on package headers only. |
| `pid` | string | The id of the package header. Set on package headers and their legs, including the after-close ADJ print of a leg. When the exchange prints the same header twice and splits the legs between the copies, only the first header is returned and all legs carry its id. |
| `ln` | integer | The position of the leg in its package, starting at 1. Set on package legs only. |
| `aid` | string | On an ADJ or ADJ% print, the id of the intraday print it adjusts. |
| `cid` | string | On a cancel, the id of the print it cancels. |
| `m` | string | The administrative message text as distributed by OPRA. |
| `rt` | boolean | True if this record was retransmitted. Omitted when false. |

## Sample Response

```json
{
  "ev": "FT",
  "i": "1792854000000000001-1",
  "t": 1792854000000000000,
  "q": 1,
  "x": 302,
  "sym": "XSP",
  "mt": "last_sale",
  "rec": "single_leg",
  "k": 781.15,
  "ct": "put",
  "exp": "2028-10-18",
  "st": "pm",
  "es": "european",
  "s": 8,
  "p": 58.19,
  "pf": "dollars",
  "cs": "4XSP",
  "pty": "delta_adjusted_initial",
  "d": -0.3638,
  "rp": 763.19,
  "m": "TEXT CFLEX XSP LST 781.15P PM EUR 10/18/2028 8 @ 58.19 4XSP DAC -0.3638 763.19"
}
```


## Plan Access

**Plan Access:** Included in select Options plans

#### Individual Plans

| Plan | Access |
| --- | --- |
| Options Basic | Not included |
| Options Starter | Not included |
| Options Developer | Not included |
| Options Advanced | Included |

#### Business Plans

| Plan | Access |
| --- | --- |
| Options Business | Not included |
| Real-time FLEX Trades Business | Included |

## Plan Recency

**Plan Recency:** Real-time

#### Individual Plans

| Plan | Recency |
| --- | --- |
| Options Basic | Not included |
| Options Starter | Not included |
| Options Developer | Not included |
| Options Advanced | Real-time |

#### Business Plans

| Plan | Recency |
| --- | --- |
| Options Business | Not included |
| Real-time FLEX Trades Business | Real-time |

## Plan History

**Plan History:** Not applicable
