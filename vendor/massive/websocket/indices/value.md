> For the full documentation index, see: https://massive.com/docs/llms.txt

# WEBSOCKET
## Indices

### Value

## Connection

| Feed | URL |
| --- | --- |
| Delayed | `wss://delayed.massive.com/indices` |
| Real-Time | `wss://socket.massive.com/indices` |

Connect to the URL for the feed that your plan includes. See the plan table below.

## Authentication

After you connect, send your API key in an `auth` message:

```json
{"action":"auth","params":"YOUR_API_KEY"}
```

The server replies with `[{"ev":"status","status":"auth_success","message":"authenticated"}]`. Send subscribe messages only after this reply.

## Subscription

The channel prefix for this feed is `V`. To subscribe, send `V.` followed by a value of the `ticker` parameter:

```json
{"action":"subscribe","params":"V.I:SPX"}
```

Separate more than one subscription with commas, for example `V.<value1>,V.<value2>`.
The `V.*` value subscribes to all `ticker` values.

**Description:**

Stream real-time index value updates for specified index tickers via WebSocket. Each message provides the index’s current value and timestamp, allowing users to monitor fluctuations in key market benchmarks or sectors throughout the trading session. This continuous feed supports live market analysis, trend identification, and integration of index-based signals into trading strategies and research.

Use Cases: Market analysis, trend detection, portfolio benchmarking, trading strategy refinement.

## Query Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `ticker` | string | Yes | Specify an index ticker using "I:" prefix or use * to subscribe to all index tickers. To subscribe to more than one index, send a comma separated list with the channel prefix on each entry, for example `A.I:SPX,A.I:NDX`. You can retrieve available index tickers from our [Index Tickers API](https://massive.com/docs/rest/indices/tickers/all-tickers).  |

## Response Attributes

| Field | Type | Description |
| --- | --- | --- |
| `ev` | enum: V | The event type. |
| `val` | number | The value of the index. |
| `T` | string | The assigned ticker of the index. |
| `t` | integer | The Timestamp in Unix MS. |

## Sample Response

```json
{
  "ev": "V",
  "val": 3988.5,
  "T": "I:SPX",
  "t": 1678220098130
}
```


## Plan Access

**Plan Access:** Included in select Indices plans

#### Individual Plans

| Plan | Access |
| --- | --- |
| Indices Basic | Not included |
| Indices Starter | Included |
| Indices Advanced | Included |

#### Business Plans

| Plan | Access |
| --- | --- |
| Cboe Main Feed (Real-Time) | Included |
| Cboe FTSE Feed (Real-Time) | Included |
| Cboe MSCI Feed (Real-Time) | Included |
| Cboe CCCY Feed (Real-Time) | Included |
| Cboe iNAV Feed (Real-Time) | Included |
| Cboe All Channels Feed (Real-Time) | Included |
| Cboe Morningstar Feed (Real-Time) | Included |
| Nasdaq GIDS Feed (Real-Time) | Included |
| CME Dow Jones Feed (Real-Time) | Included |
| Cboe Main Feed (Delayed) | Included |
| Cboe FTSE Feed (Delayed) | Included |
| Cboe MSCI Feed (Delayed) | Included |
| Cboe CCCY Feed (Delayed) | Included |
| Cboe iNAV Feed (Delayed) | Included |
| Cboe All Channels Feed (Delayed) | Included |
| Cboe Morningstar Feed (Delayed) | Included |
| Nasdaq GIDS Feed (Delayed) | Included |
| CME Dow Jones Feed (Delayed) | Included |

## Plan Recency

**Plan Recency:** 15-minute delayed or real-time

#### Individual Plans

| Plan | Recency |
| --- | --- |
| Indices Basic | Not included |
| Indices Starter | 15-minute delayed |
| Indices Advanced | Real-time |

#### Business Plans

| Plan | Recency |
| --- | --- |
| Cboe Main Feed (Real-Time) | Real-time |
| Cboe FTSE Feed (Real-Time) | Real-time |
| Cboe MSCI Feed (Real-Time) | Real-time |
| Cboe CCCY Feed (Real-Time) | Real-time |
| Cboe iNAV Feed (Real-Time) | Real-time |
| Cboe All Channels Feed (Real-Time) | Real-time |
| Cboe Morningstar Feed (Real-Time) | Real-time |
| Nasdaq GIDS Feed (Real-Time) | Real-time |
| CME Dow Jones Feed (Real-Time) | Real-time |
| Cboe Main Feed (Delayed) | 15-minute delayed |
| Cboe FTSE Feed (Delayed) | 15-minute delayed |
| Cboe MSCI Feed (Delayed) | 15-minute delayed |
| Cboe CCCY Feed (Delayed) | 15-minute delayed |
| Cboe iNAV Feed (Delayed) | 15-minute delayed |
| Cboe All Channels Feed (Delayed) | 15-minute delayed |
| Cboe Morningstar Feed (Delayed) | 15-minute delayed |
| Nasdaq GIDS Feed (Delayed) | 15-minute delayed |
| CME Dow Jones Feed (Delayed) | 15-minute delayed |

## Plan History

**Plan History:** Not applicable to websockets
