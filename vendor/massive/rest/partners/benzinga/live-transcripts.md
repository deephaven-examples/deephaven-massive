> For the full documentation index, see: https://massive.com/docs/llms.txt

# REST
## Partners

### Live Earnings Call Transcripts

**Endpoint:** `GET /benzinga/v1/live-transcripts`

**Description:**

Real-time, sentence-by-sentence transcripts of earnings calls and other corporate conference calls from Benzinga, delivered while the call is in progress. Each row carries the transcribed sentence, the speaker (when available), a per-sentence confidence score, word-level timing, and the call's identifying metadata. Rows are retained for 48 hours after the call. A request with no parameters returns the newest sentences across all calls. To follow a call as it happens, filter by `ticker` and sort by `last_updated.asc` to read the transcript in order. On each subsequent request, set `last_updated.gte` to the latest `last_updated` value you have received to return only the rows added since the last request.

Use Cases: Live earnings monitoring, real-time sentiment signals, automated alerting, low-latency trading strategies.

## Query Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `ticker` | string | No | The stock ticker symbol for the company associated with the conference call. |
| `ticker.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `ticker.gt` | string | No | Filter greater than the value. |
| `ticker.gte` | string | No | Filter greater than or equal to the value. |
| `ticker.lt` | string | No | Filter less than the value. |
| `ticker.lte` | string | No | Filter less than or equal to the value. |
| `status` | string | No | The type of row. Possible values: in_progress (a transcribed sentence), live_completed (a single row with no sentence that marks the end of the call), started (marks the start of a call). |
| `status.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `status.gt` | string | No | Filter greater than the value. |
| `status.gte` | string | No | Filter greater than or equal to the value. |
| `status.lt` | string | No | Filter less than the value. |
| `status.lte` | string | No | Filter less than or equal to the value. |
| `last_updated` | string | No | The timestamp (formatted as an ISO 8601 timestamp) when this row was last updated. To fetch only new rows, filter with last_updated.gte and sort by last_updated ascending. Value must be an integer timestamp in milliseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated.gt` | string | No | Filter greater than the value. Value must be an integer timestamp in milliseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated.gte` | string | No | Filter greater than or equal to the value. Value must be an integer timestamp in milliseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated.lt` | string | No | Filter less than the value. Value must be an integer timestamp in milliseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated.lte` | string | No | Filter less than or equal to the value. Value must be an integer timestamp in milliseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `limit` | integer | No | Limit the maximum number of results returned. Defaults to '100' if not specified. The maximum allowed limit is '1000'. |
| `sort` | string | No | A comma separated list of sort columns. For each column, append '.asc' or '.desc' to specify the sort direction. The sort column defaults to 'last_updated' if not specified. The sort order defaults to 'desc' if not specified. |
| `fields` | string | No | A comma-separated list of fields to return for each result (e.g. `benzinga_call_id,benzinga_transcript_id,call_start_time`). If omitted, all fields are returned. When set, each result contains only the fields you list; every other field is dropped, even fields a full response always includes. Nested fields can be specified using dot notation (for example, `parent.child`). |

## Response Formats

This endpoint returns JSON by default, and Apache Arrow when the request sends `Accept: application/vnd.apache.arrow.file`. The Arrow body has no `next_url`; to page through results, read the next page's URL from the `Link` response header (`rel="next"`).

## Response Attributes

| Field | Type | Description |
| --- | --- | --- |
| `next_url` | string | If present, this value can be used to fetch the next page. |
| `request_id` | string | A request id assigned by the server. |
| `results` | array[object] | The results for this request. |
| `results[].benzinga_call_id` | string | The unique identifier used by Benzinga for the conference call. |
| `results[].benzinga_transcript_id` | string | The identifier used by Benzinga for the transcript of this call. |
| `results[].call_start_time` | string | The timestamp (formatted as an ISO 8601 timestamp) when the conference call was scheduled to start. |
| `results[].call_title` | string | The title of the conference call or earnings event. |
| `results[].company_name` | string | The name of the company holding the conference call. |
| `results[].confidence_score` | number | The confidence score of the transcription for this sentence, ranging from 0 to 1. |
| `results[].created` | string | The timestamp (formatted as an ISO 8601 timestamp) when Benzinga created this transcript sentence. |
| `results[].cusip` | string | The CUSIP identifier of the company's stock. |
| `results[].end_offset_ms` | integer | The offset from the start of the call, in milliseconds, at which this sentence ends. |
| `results[].exchange` | string | The code of the exchange where the company's stock is listed. |
| `results[].fiscal_period` | string | The fiscal period the call covers. |
| `results[].fiscal_year` | integer | The fiscal year the call covers. |
| `results[].isin` | string | The International Securities Identification Number (ISIN) of the company's stock. |
| `results[].last_updated` | string | The timestamp (formatted as an ISO 8601 timestamp) when this row was last updated. To fetch only new rows, filter with last_updated.gte and sort by last_updated ascending. |
| `results[].sentence` | string | The transcribed text of this sentence. |
| `results[].sequence` | integer | The position of this sentence within its call. |
| `results[].speaker` | string | The name or role of the person speaking this sentence, subject to availability. |
| `results[].start_offset_ms` | integer | The offset from the start of the call, in milliseconds, at which this sentence begins. |
| `results[].status` | string | The type of row. Possible values: in_progress (a transcribed sentence), live_completed (a single row with no sentence that marks the end of the call), started (marks the start of a call). |
| `results[].ticker` | string | The stock ticker symbol for the company associated with the conference call. |
| `results[].transcription_mode` | string | The mode of transcription. |
| `results[].webcast_url` | string | The URL to the live webcast of the conference call. |
| `results[].words` | array[object] | The individual words of the sentence. Each has text, confidence (0 to 1), and start and end offsets in milliseconds from the start of the call. |
| `status` | enum: OK | The status of this request's response. |

## Sample Response

```json
{
  "count": 1,
  "request_id": 1,
  "results": [
    {
      "benzinga_call_id": "6ae3ba295ba051d9855284ba",
      "benzinga_transcript_id": "780317d1-9b63-46e4-b902-51062b2a85d2",
      "call_start_time": "2026-11-13T15:00:00Z",
      "call_title": "ECC Conference Call",
      "company_name": "Eagle Point Credit Co",
      "confidence_score": 0.451777,
      "created": "2026-11-13T15:20:38Z",
      "cusip": "269808101",
      "end_offset_ms": 1237200,
      "exchange": "NYSE",
      "fiscal_period": "Q3",
      "fiscal_year": 2026,
      "isin": "US2698081013",
      "last_updated": "2026-11-13T15:20:38Z",
      "sentence": "In your prepared remarks.",
      "sequence": 153,
      "speaker": "John Smith",
      "start_offset_ms": 1236400,
      "status": "in_progress",
      "ticker": "ECC",
      "transcription_mode": "live",
      "webcast_url": "https://viavid.webcasts.com/starthere.jsp?ei=1728974&tp_key=0e0251e19e",
      "words": [
        {
          "confidence": 0.629061,
          "end": 1236480,
          "start": 1236400,
          "text": "In"
        },
        {
          "confidence": 0.95626,
          "end": 1236560,
          "start": 1236480,
          "text": "your"
        },
        {
          "confidence": 0.976344,
          "end": 1236720,
          "start": 1236640,
          "text": "prepared"
        },
        {
          "confidence": 0.62419,
          "end": 1237200,
          "start": 1236960,
          "text": "remarks."
        }
      ]
    }
  ],
  "status": "OK"
}
```


## Plan Access

**Plan Access:** Included in select Benzinga expansion plans

#### Individual Plans

| Plan | Access |
| --- | --- |
| Benzinga Transcripts | Included |

#### Business Plans

| Plan | Access |
| --- | --- |
| Benzinga Transcripts Business | Included |

## Plan Recency

**Plan Recency:** Updated in real time

#### Individual Plans

| Plan | Recency |
| --- | --- |
| Benzinga Transcripts | Updated in real time |

#### Business Plans

| Plan | Recency |
| --- | --- |
| Benzinga Transcripts Business | Updated in real time |

## Plan History

**Plan History:** Not applicable to this endpoint
