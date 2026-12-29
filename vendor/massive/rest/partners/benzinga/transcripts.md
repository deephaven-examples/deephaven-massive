> For the full documentation index, see: https://massive.com/docs/llms.txt

# REST
## Partners

### Earnings Call Transcripts

**Endpoint:** `GET /benzinga/v1/transcripts`

**Description:**

Retrieve the latest available transcripts of earnings calls and corporate conference calls from Benzinga.

Live (`live`) transcripts provide cumulative snapshots updated approximately once per minute during active calls. Post-call (`non_live`) transcripts are generated from recordings after the call ends, allowing for further processing and improved transcription accuracy. When both modes are available, they are returned as separate results, with confidence scores at the transcript and segment levels. Each result also includes Benzinga's summary of the call and a sentiment score for that summary, when available.

Unlike the [Live Earnings Call Transcripts](/docs/rest/partners/benzinga/live-transcripts) endpoint, which delivers individual sentences in real time, this endpoint allows customers to periodically retrieve the latest available transcript without assembling sentences themselves.

Use Cases: Earnings analysis, sentiment analysis, AI-powered financial research and automated note generation.

## Query Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `ticker` | string | No | The stock ticker symbol for the company associated with the conference call. |
| `ticker.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `ticker.gt` | string | No | Filter greater than the value. |
| `ticker.gte` | string | No | Filter greater than or equal to the value. |
| `ticker.lt` | string | No | Filter less than the value. |
| `ticker.lte` | string | No | Filter less than or equal to the value. |
| `benzinga_call_id` | string | No | The unique identifier used by Benzinga for the conference call. |
| `benzinga_call_id.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `benzinga_call_id.gt` | string | No | Filter greater than the value. |
| `benzinga_call_id.gte` | string | No | Filter greater than or equal to the value. |
| `benzinga_call_id.lt` | string | No | Filter less than the value. |
| `benzinga_call_id.lte` | string | No | Filter less than or equal to the value. |
| `transcription_mode` | string | No | The mode of transcription. Possible values: live (transcribed in real time during the call), non_live (transcribed from the recording after the call ended), or null. |
| `transcription_mode.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `transcription_mode.gt` | string | No | Filter greater than the value. |
| `transcription_mode.gte` | string | No | Filter greater than or equal to the value. |
| `transcription_mode.lt` | string | No | Filter less than the value. |
| `transcription_mode.lte` | string | No | Filter less than or equal to the value. |
| `status` | string | No | The status of the call: scheduled (on the calendar, not started), started or in_progress (live capture running), live_completed (live capture done, full-recording transcript pending), completed (processing finished; the final transcript), failed (capture or processing failed), invalid (not a usable call, such as a bad stream or the wrong event) or link_extraction_failed (no stream link found on the webcast page). A status can change: failed and invalid can become completed when Benzinga processes the call again. Other values may appear if Benzinga adds a status. A call that Benzinga deletes keeps its rows and last status here; /benzinga/v1/calls shows it as deleted. |
| `status.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `start_time` | string | No | The timestamp (formatted as an ISO 8601 timestamp) when the conference call starts or started, as Benzinga reports it; a future time for a scheduled call. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `start_time.gt` | string | No | Filter greater than the value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `start_time.gte` | string | No | Filter greater than or equal to the value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `start_time.lt` | string | No | Filter less than the value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `start_time.lte` | string | No | Filter less than or equal to the value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated` | string | No | The timestamp (formatted as an ISO 8601 timestamp, UTC, microsecond precision) when Massive received this version of the call's transcripts from Benzinga. A newer version (a growing live transcript, a final transcript, a correction) has a later value; delivering the same version again keeps its original time. Benzinga's own update time is not this value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated.gt` | string | No | Filter greater than the value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated.gte` | string | No | Filter greater than or equal to the value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated.lt` | string | No | Filter less than the value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `last_updated.lte` | string | No | Filter less than or equal to the value. Value must be an integer timestamp in microseconds, formatted 'yyyy-mm-dd', or ISO 8601/RFC 3339 (e.g. '2024-05-28T20:27:41Z'). |
| `fiscal_year` | integer | No | The fiscal year the call covers. Value must be an integer. |
| `fiscal_year.gt` | integer | No | Filter greater than the value. Value must be an integer. |
| `fiscal_year.gte` | integer | No | Filter greater than or equal to the value. Value must be an integer. |
| `fiscal_year.lt` | integer | No | Filter less than the value. Value must be an integer. |
| `fiscal_year.lte` | integer | No | Filter less than or equal to the value. Value must be an integer. |
| `fiscal_period` | string | No | The fiscal period the call covers. |
| `fiscal_period.any_of` | string | No | Filter equal to any of the values. Multiple values can be specified by using a comma separated list. |
| `fiscal_period.gt` | string | No | Filter greater than the value. |
| `fiscal_period.gte` | string | No | Filter greater than or equal to the value. |
| `fiscal_period.lt` | string | No | Filter less than the value. |
| `fiscal_period.lte` | string | No | Filter less than or equal to the value. |
| `limit` | integer | No | Limit the maximum number of results returned. Defaults to '10' if not specified. The maximum allowed limit is '100'. |
| `sort` | string | No | A comma separated list of sort columns. For each column, append '.asc' or '.desc' to specify the sort direction. The sort column defaults to 'start_time' if not specified. The sort order defaults to 'desc' if not specified. |
| `fields` | string | No | A comma-separated list of fields to return for each result (e.g. `benzinga_call_id,benzinga_transcript_id,call_title`). If omitted, all fields are returned. When set, each result contains only the fields you list; every other field is dropped, even fields a full response always includes. Nested fields can be specified using dot notation (for example, `parent.child`). |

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
| `results[].call_title` | string | The title of the conference call or earnings event. |
| `results[].company_name` | string | The name of the company holding the conference call. |
| `results[].confidence_score` | number | The confidence score of the transcription, ranging from 0 to 1. Benzinga sets it once the transcript is finished; 0 means it has not been measured. |
| `results[].created` | string | The timestamp (formatted as an ISO 8601 timestamp) when Benzinga created the call record. |
| `results[].description` | string | Additional descriptive information about the conference call. |
| `results[].duration` | integer | The duration of the conference call in minutes. |
| `results[].end_time` | string | The timestamp (formatted as an ISO 8601 timestamp) when the conference call ended, or null while it has not ended. |
| `results[].exchange` | string | The exchange where the company's stock is listed. |
| `results[].fiscal_period` | string | The fiscal period the call covers. |
| `results[].fiscal_year` | integer | The fiscal year the call covers. |
| `results[].headline` | string | A concise headline or summary describing the key themes and outcomes of the conference call. |
| `results[].language` | string | The language code of the transcript (e.g., en-US for US English). |
| `results[].last_updated` | string | The timestamp (formatted as an ISO 8601 timestamp, UTC, microsecond precision) when Massive received this version of the call's transcripts from Benzinga. A newer version (a growing live transcript, a final transcript, a correction) has a later value; delivering the same version again keeps its original time. Benzinga's own update time is not this value. |
| `results[].segments` | array[object] | The transcript's segments as Benzinga delivers them, in Benzinga's order, or null when Benzinga sends none. Each segment has segment_id (Benzinga's identifier of the segment within the transcript), speaker (empty for live transcripts), start_time and end_time (offsets in milliseconds as strings, exactly as Benzinga sends them, and can be negative; a live transcript uses the same clock as start_offset_ms and end_offset_ms in live-transcripts for the same call, while a non-live transcript is timed from its own recording, so its offsets are not comparable with live ones), confidence (the transcription confidence of the segment, 0 to 1), text, and sentiment (always 0 for live transcripts, which are not scored). |
| `results[].start_time` | string | The timestamp (formatted as an ISO 8601 timestamp) when the conference call starts or started, as Benzinga reports it; a future time for a scheduled call. |
| `results[].status` | string | The status of the call: scheduled (on the calendar, not started), started or in_progress (live capture running), live_completed (live capture done, full-recording transcript pending), completed (processing finished; the final transcript), failed (capture or processing failed), invalid (not a usable call, such as a bad stream or the wrong event) or link_extraction_failed (no stream link found on the webcast page). A status can change: failed and invalid can become completed when Benzinga processes the call again. Other values may appear if Benzinga adds a status. A call that Benzinga deletes keeps its rows and last status here; /benzinga/v1/calls shows it as deleted. |
| `results[].summary` | string | Benzinga's summary of the call, as plain text, or null when it has none. It covers the whole call, not one transcript. |
| `results[].summary_sentiment` | number | The sentiment score Benzinga gives the call's summary, or null when it has none. |
| `results[].ticker` | string | The stock ticker symbol for the company associated with the conference call. |
| `results[].transcript_text` | string | The full text of the transcript, or null when the call has no transcript yet. |
| `results[].transcription_mode` | string | The mode of transcription. Possible values: live (transcribed in real time during the call), non_live (transcribed from the recording after the call ended), or null. |
| `results[].webcast_url` | string | The URL to the live webcast or recording of the conference call. |
| `status` | enum: OK | The status of this request's response. |

## Sample Response

```json
{
  "count": 1,
  "request_id": 1,
  "results": [
    {
      "benzinga_call_id": "6a0000000000000000000001",
      "benzinga_transcript_id": "00000000-0000-4000-8000-000000000001",
      "call_title": "Example Corp Q3 2026 Earnings Call",
      "company_name": "Example Corp",
      "confidence_score": 0.95,
      "created": "2026-11-06T12:00:00Z",
      "description": "Example Corp third quarter 2026 results.",
      "duration": 58,
      "end_time": "2026-11-13T15:58:20Z",
      "exchange": "NASDAQ",
      "fiscal_period": "Q3",
      "fiscal_year": 2026,
      "headline": "Example Corp reports higher quarterly revenue and raises full-year guidance.",
      "language": "en-US",
      "last_updated": "2026-11-13T16:05:12Z",
      "segments": [
        {
          "confidence": 0.97,
          "end_time": "6480",
          "segment_id": 0,
          "sentiment": 0.5,
          "speaker": "Operator",
          "start_time": "160",
          "text": "Good morning and welcome to the Example Corp third quarter call."
        },
        {
          "confidence": 0.95,
          "end_time": "12040",
          "segment_id": 1,
          "sentiment": 0.8,
          "speaker": "Jane Doe",
          "start_time": "6720",
          "text": "Revenue grew in every region..."
        }
      ],
      "start_time": "2026-11-13T15:00:00Z",
      "status": "completed",
      "summary": "Example Corp reported higher third quarter revenue, with growth in every region.\nThe company raised its full-year guidance.",
      "summary_sentiment": 0.8,
      "ticker": "EXMP",
      "transcript_text": "Good morning and welcome to the Example Corp third quarter call. Revenue grew in every region...",
      "transcription_mode": "non_live",
      "webcast_url": "https://example.com/webcast/exmp-q3-2026"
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

**Plan Recency:** Updated every minute

#### Individual Plans

| Plan | Recency |
| --- | --- |
| Benzinga Transcripts | Updated every minute |

#### Business Plans

| Plan | Recency |
| --- | --- |
| Benzinga Transcripts Business | Updated every minute |

## Plan History

**Plan History:** Records date back to July 23, 2024

#### Individual Plans

| Plan | History |
| --- | --- |
| Benzinga Transcripts | 1 year |

#### Business Plans

| Plan | History |
| --- | --- |
| Benzinga Transcripts Business | All history |
