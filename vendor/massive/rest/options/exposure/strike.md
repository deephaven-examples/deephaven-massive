> For the full documentation index, see: https://massive.com/docs/llms.txt

# REST
## Options

### Exposure by Strike

**Endpoint:** `GET /options/v1/analytics/strike`

**Description:**

Retrieve daily options analytics per underlying asset and strike price, summed over
all expiration dates: open interest with calls and puts split out, net gamma exposure,
and delta exposure. Each record counts only standard contracts that deliver 100 shares.
Filter by `underlying_ticker`, by `strike_price` for a single strike or a strike range,
and by `date` for a single day or a date range.

The `date` field is the trading session each figure is for. Open interest is published
each morning for the prior session; the Greeks-based exposure values are measured 15
minutes before the close on that session.

Use Cases: Gamma exposure profiles by strike, support and resistance levels, dealer
positioning, options flow modeling.

## Query Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `underlying_ticker` | string | No | The ticker of the underlying asset (e.g., AAPL). The values cover every root on the underlying asset. |
| `underlying_ticker.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `strike_price` | number | No | The strike price. The values sum the contracts of all expiration dates at this strike price. Value must be a floating point number. |
| `strike_price.gt` | number | No | Filter greater than the value. Value must be a floating point number. |
| `strike_price.gte` | number | No | Filter greater than or equal to the value. Value must be a floating point number. |
| `strike_price.lt` | number | No | Filter less than the value. Value must be a floating point number. |
| `strike_price.lte` | number | No | Filter less than or equal to the value. Value must be a floating point number. |
| `date` | string | No | The trading date the values apply to (formatted as YYYY-MM-DD). Open interest is as published the morning of date, for the prior trading day's close. Greeks are from 15 minutes before the close on date. Value must be formatted 'yyyy-mm-dd'. |
| `date.gt` | string | No | Filter greater than the value. Value must be formatted 'yyyy-mm-dd'. |
| `date.gte` | string | No | Filter greater than or equal to the value. Value must be formatted 'yyyy-mm-dd'. |
| `date.lt` | string | No | Filter less than the value. Value must be formatted 'yyyy-mm-dd'. |
| `date.lte` | string | No | Filter less than or equal to the value. Value must be formatted 'yyyy-mm-dd'. |
| `limit` | integer | No | Limit the maximum number of results returned. Defaults to '1000' if not specified. The maximum allowed limit is '50000'. |
| `sort` | string | No | A comma separated list of sort columns. For each column, append '.asc' or '.desc' to specify the sort direction. The sort column defaults to 'date' if not specified. The sort order defaults to 'desc' if not specified. |
| `fields` | string | No | A comma-separated list of fields to return for each result (e.g. `date,delta_exposure,excluded_open_interest`). If omitted, all fields are returned. When set, each result contains only the fields you list; every other field is dropped, even fields a full response always includes. Nested fields can be specified using dot notation (for example, `parent.child`). |

## Response Formats

This endpoint returns JSON by default, and Apache Arrow when the request sends `Accept: application/vnd.apache.arrow.file`. The Arrow body has no `next_url`; to page through results, read the next page's URL from the `Link` response header (`rel="next"`).

## Response Attributes

| Field | Type | Description |
| --- | --- | --- |
| `next_url` | string | If present, this value can be used to fetch the next page. |
| `request_id` | string | A request id assigned by the server. |
| `results` | array[object] | The results for this request. |
| `results[].date` | string | The trading date the values apply to (formatted as YYYY-MM-DD). Open interest is as published the morning of date, for the prior trading day's close. Greeks are from 15 minutes before the close on date. |
| `results[].delta_exposure` | number | Delta exposure in dollars: the sum of open interest x 100 x delta x underlying_price. Put deltas are negative. Null if no contract has Greeks. |
| `results[].excluded_open_interest` | integer | Open interest of binary options and of the contracts that do not have a standard deliverable of 100 shares, for example contracts adjusted after a corporate action. These contracts are not in any other field. |
| `results[].gamma_exposure` | number | Net gamma exposure in dollars per 1% move of the underlying price: the sum of open interest x 100 x gamma x underlying_price² x 0.01, with calls positive and puts negative. Null if no contract has Greeks. |
| `results[].gamma_exposure_calls` | number | Gamma exposure of the call contracts (positive). Null if no call contract has Greeks. |
| `results[].gamma_exposure_puts` | number | Gamma exposure of the put contracts (negative). Null if no put contract has Greeks. |
| `results[].open_interest` | integer | Total open interest of the standard (not binary) contracts with a standard deliverable of 100 shares. |
| `results[].open_interest_calls` | integer | Total open interest of the standard (not binary) call contracts with a standard deliverable of 100 shares. |
| `results[].open_interest_puts` | integer | Total open interest of the standard (not binary) put contracts with a standard deliverable of 100 shares. |
| `results[].open_interest_with_greeks` | integer | Open interest of the contracts that count in the exposure values: contracts with open interest above 0 and a gamma and a delta. |
| `results[].strike_price` | number | The strike price. The values sum the contracts of all expiration dates at this strike price. |
| `results[].underlying_price` | number | The underlying price used for the Greeks: the last SIP trade, or the last published index value, at or before 15 minutes before the close. Null if no contract at this strike price has Greeks. |
| `results[].underlying_ticker` | string | The ticker of the underlying asset (e.g., AAPL). The values cover every root on the underlying asset. |
| `status` | enum: OK | The status of this request's response. |

## Sample Response

```json
{
  "next_url": "https://api.massive.com/options/v1/analytics/strike?cursor=YXA9ZGF0ZT0yMDI2LTEwLTI5JnVuZGVybHlpbmdfdGlja2VyPUFBUEwmc3RyaWtlX3ByaWNlPTI3NSZsaW1pdD0yJnNvcnQ9ZGF0ZS5kZXNj",
  "request_id": "8c1f4a7e2d9b4c6a8e0f3b5d7a9c2e4f",
  "results": [
    {
      "date": "2026-10-29",
      "delta_exposure": 1210104246.61,
      "excluded_open_interest": 0,
      "gamma_exposure": -6163058.32,
      "gamma_exposure_calls": 8429392.85,
      "gamma_exposure_puts": -14592451.17,
      "open_interest": 121620,
      "open_interest_calls": 42255,
      "open_interest_puts": 79365,
      "open_interest_with_greeks": 120246,
      "strike_price": 270,
      "underlying_price": 349.5103,
      "underlying_ticker": "AAPL"
    },
    {
      "date": "2026-10-29",
      "delta_exposure": 327167756.5,
      "excluded_open_interest": 0,
      "gamma_exposure": -3144262.25,
      "gamma_exposure_calls": 2151783.38,
      "gamma_exposure_puts": -5296045.63,
      "open_interest": 41946,
      "open_interest_calls": 11138,
      "open_interest_puts": 30808,
      "open_interest_with_greeks": 41279,
      "strike_price": 275,
      "underlying_price": 349.5103,
      "underlying_ticker": "AAPL"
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
| Options Exposure Business | Included |

## Plan Recency

**Plan Recency:** End-of-day (updated daily)

#### Individual Plans

| Plan | Recency |
| --- | --- |
| Options Basic | Not included |
| Options Starter | Not included |
| Options Developer | Not included |
| Options Advanced | End-of-day |

#### Business Plans

| Plan | Recency |
| --- | --- |
| Options Business | Not included |
| Options Exposure Business | End-of-day |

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
| Options Exposure Business | All history |
