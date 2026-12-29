> For the full documentation index, see: https://massive.com/docs/llms.txt

# REST
## Options

### Flex Trades

**Endpoint:** `GET /options/v1/flex-trades`

**Description:**

Retrieve Flex (Flexible Exchange) option trades parsed from the OPRA administrative
feed into structured records. Each Flex print arrives as a single record with its
multi-leg package, any delta-adjusted-at-close (DAC) adjustment, and related cancels
already linked, so a complete trade can be read without reassembling it from the raw
free-text admin channel. Flex options are customized, exchange-traded contracts whose
strike, expiration, exercise style, and settlement are negotiated beyond what standard
listed options allow.

Narrow results by underlying ticker or timestamp range, and group the legs of a trade
through their shared package identifier. Package legs are linked by order and timing,
since the exchange does not name the package in the leg text.

For a delta-adjusted trade, the price on the intraday print is provisional. The final
premium is in `final_price` on the after-close ADJ record whose `adjusts_id` matches the
intraday print's `id`. `final_price` is omitted when the result is not a real premium
(see the field description).

## Query Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `timestamp` | string | No | The SIP timestamp in Unix nanoseconds. Value must be an integer timestamp in nanoseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `timestamp.gt` | string | No | Filter greater than the value. Value must be an integer timestamp in nanoseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `timestamp.gte` | string | No | Filter greater than or equal to the value. Value must be an integer timestamp in nanoseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `timestamp.lt` | string | No | Filter less than the value. Value must be an integer timestamp in nanoseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `timestamp.lte` | string | No | Filter less than or equal to the value. Value must be an integer timestamp in nanoseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `underlying_ticker` | string | No | The underlying symbol as printed by the exchange. Omitted on a package header whose legs are on different underlyings. |
| `underlying_ticker.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `limit` | integer | No | Limit the maximum number of results returned. Defaults to '1000' if not specified. The maximum allowed limit is '50000'. |
| `sort` | string | No | A comma separated list of sort columns. For each column, append '.asc' or '.desc' to specify the sort direction. The sort column defaults to 'timestamp' if not specified. The sort order defaults to 'asc' if not specified. |
| `fields` | string | No | A comma-separated list of fields to return for each result (e.g. `adjusts_id,cancels_id,clearing_symbol`). If omitted, all fields are returned. When set, each result contains only the fields you list; every other field is dropped, even fields a full response always includes. Nested fields can be specified using dot notation (for example, `parent.child`). |

## Response Formats

This endpoint returns JSON by default, and Apache Arrow when the request sends `Accept: application/vnd.apache.arrow.file`. The Arrow body has no `next_url`; to page through results, read the next page's URL from the `Link` response header (`rel="next"`).

## Response Attributes

| Field | Type | Description |
| --- | --- | --- |
| `next_url` | string | If present, this value can be used to fetch the next page. |
| `request_id` | string | A request id assigned by the server. |
| `results` | array[object] | The results for this request. |
| `results[].adjusts_id` | string | On an ADJ or ADJ% print, the id of the intraday print it adjusts. |
| `results[].cancels_id` | string | On a cancel, the id of the print it cancels. Always omitted for now: Cboe, the only exchange parsed so far, publishes no FLEX cancels. |
| `results[].clearing_symbol` | string | The OCC clearing symbol as printed (e.g. 4SPY). Omitted on package headers. |
| `results[].closing_price` | number | The underlying closing price on an ADJ or ADJ% print. |
| `results[].contract_type` | string | Possible values: call, put. Omitted on package headers. |
| `results[].date` | string | The trade date (formatted as YYYY-MM-DD). |
| `results[].delta` | number | The delta of a DAC or ADJ print. |
| `results[].dollar_strike_price` | number | The strike price converted to dollars on an ADJ% print. |
| `results[].equity_leg_count` | integer | The number of package legs that are stock trades, not reported as FLEX prints. Set on package headers only. |
| `results[].exchange` | integer | The exchange ID. See Exchanges mapping for details. |
| `results[].exercise_style` | string | Possible values: american, european. Omitted on a package header whose legs mix exercise styles. |
| `results[].expiration_date` | string | The contract expiration date (formatted as YYYY-MM-DD). Omitted on package headers. |
| `results[].final_price` | number | The final dollar premium of an ADJ or ADJ% print: price + (closing_price - reference_price) * delta for ADJ, the printed dollar price for ADJ%. Omitted when the per-leg result is not a real premium: on legs of packages where the exchange printed the same ±1 package delta on every leg, and when the result is negative. |
| `results[].id` | string | The unique identifier for this print, composed of the SIP timestamp and the sequence number. Matches the id of the admin message it was parsed from. |
| `results[].leg_count` | integer | The total number of legs in the package, including standard (listed) option and equity legs that are not printed as FLEX text. Set on package headers and legs. |
| `results[].leg_number` | integer | The position of the leg in its package, starting at 1. Set on package legs only. |
| `results[].message` | string | The administrative message text as distributed by OPRA. |
| `results[].message_type` | string | Whether the print reports a trade or cancels one. Possible values: last_sale, cancel. |
| `results[].package_id` | string | The id of the package header. Set on package headers and their legs, including the after-close ADJ print of a leg. When the exchange prints the same header twice and splits the legs between the copies, only the first header is returned and all legs carry its id. |
| `results[].price` | number | The premium as printed. On a package header, the net package price, which may be negative. |
| `results[].price_format` | string | How price and strike_price are expressed. Possible values: dollars, percent (of the underlying's closing value). Omitted on package headers. |
| `results[].price_type` | string | Possible values: standard, delta_adjusted_initial (an intraday DAC print), delta_adjusted_final (the after-close ADJ print of a DAC trade), percent_adjusted (the after-close ADJ% print of a percent trade). Omitted on package headers. |
| `results[].record_type` | string | Possible values: single_leg (a standalone FLEX trade), package (the header of a multi-leg package, carrying the net package price), package_leg (one FLEX leg of a package). |
| `results[].reference_price` | number | The underlying reference price of a DAC or ADJ print. |
| `results[].retransmission` | boolean | True if this record was retransmitted. Omitted when false. |
| `results[].sequence_number` | integer | The sequence number represents the sequence in which admin events happened. These are increasing and unique, but will not always be sequential. |
| `results[].settlement` | string | Possible values: am, pm, asian. Omitted on a package header whose legs mix settlements, or that does not print a settlement. |
| `results[].size` | integer | The number of contracts. On a package header, the package quantity; a leg's size may differ from it in ratio packages. |
| `results[].standard_leg_count` | integer | The number of package legs that are standard (listed) options, reported as regular trades rather than FLEX prints. Set on package headers only. |
| `results[].strike_price` | number | The strike price, in dollars, or in percent of the underlying close when price_format is percent. Omitted on package headers. |
| `results[].timestamp` | integer | The SIP timestamp in Unix nanoseconds. |
| `results[].underlying_ticker` | string | The underlying symbol as printed by the exchange. Omitted on a package header whose legs are on different underlyings. |
| `status` | enum: OK | The status of this request's response. |

## Sample Response

```json
{
  "next_url": "https://api.massive.com/options/v1/flex-trades?cursor=YXA9dGltZXN0YW1wPTE3OTI3ODM5NjM5MTA4ODMyNjImbGltaXQ9MiZzb3J0PXRpbWVzdGFtcC5hc2M",
  "request_id": "4c2a9e7b1f3d4a8e9b0c6d5e2f1a3b7c",
  "results": [
    {
      "date": "2026-10-23",
      "equity_leg_count": 0,
      "exchange": 302,
      "exercise_style": "european",
      "id": "1792783963910878813-2685285569",
      "leg_count": 4,
      "message": "TEXT CFLEX SPY LST PM EUR 4 LEGS 3 @ 756.61",
      "message_type": "last_sale",
      "package_id": "1792783963910878813-2685285569",
      "price": 756.61,
      "record_type": "package",
      "sequence_number": 2685285569,
      "settlement": "pm",
      "size": 3,
      "standard_leg_count": 0,
      "timestamp": 1792783963910878700,
      "underlying_ticker": "SPY"
    },
    {
      "clearing_symbol": "4SPY",
      "contract_type": "call",
      "date": "2026-10-23",
      "delta": 1,
      "exchange": 302,
      "exercise_style": "european",
      "expiration_date": "2027-06-30",
      "id": "1792783963910883262-2685285570",
      "leg_count": 4,
      "leg_number": 1,
      "message": "TEXT CFLEX SPY LST 5.60C PM EUR 06/30/2027 3 @ 749.92 4SPY DAC 1.0000 760.94",
      "message_type": "last_sale",
      "package_id": "1792783963910878813-2685285569",
      "price": 749.92,
      "price_format": "dollars",
      "price_type": "delta_adjusted_initial",
      "record_type": "package_leg",
      "reference_price": 760.94,
      "sequence_number": 2685285570,
      "settlement": "pm",
      "size": 3,
      "strike_price": 5.6,
      "timestamp": 1792783963910883300,
      "underlying_ticker": "SPY"
    }
  ],
  "status": "OK"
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

**Plan History:** Records date back to September 1, 2022

#### Individual Plans

| Plan | History |
| --- | --- |
| Options Basic | Not included |
| Options Starter | Not included |
| Options Developer | Not included |
| Options Advanced | All history |

#### Business Plans

| Plan | History |
| --- | --- |
| Options Business | Not included |
| Real-time FLEX Trades Business | All history |
