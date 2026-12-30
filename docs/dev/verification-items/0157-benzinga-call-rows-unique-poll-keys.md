# 157. Do the Benzinga conference-call rows have unique poll keys?

Date: 2026-12-29

Status: open

Unknown: whether these keys name one row each, as Massive's pages suggest but don't say:

- `m.partners.benzinga.calls()`: `benzinga_call_id`.
- `m.partners.benzinga.transcripts()`: `benzinga_call_id` and `transcription_mode`. The page says a
  call's live and post-call transcripts "are returned as separate results".
- `m.partners.benzinga.live_transcripts()`: `benzinga_call_id`, `status`, and `sequence`. The page
  says one row marks the end of a call, and one its start, but not how their `sequence` is numbered.

Also unknown is whether Massive ever leaves out the time a row is dated by. Its schema doesn't
require `start_time` on a call or a transcript, nor `last_updated` on a sentence.

Meanwhile each dataset's `poll()` uses these keys. Two rows with one key would show as one in a
polled table, or, for the live transcripts, the second would never be appended. A row without its
time is withheld and shows in `m.problems()`.

Verified by the three tests named `test_benzinga_calls_...`, `test_benzinga_transcripts_...`, and
`test_benzinga_live_sentences_...` in `tests/namespaces/test_partners_integration.py`, which read the
newest rows of each endpoint and fail on a shared key or a withheld row. They need a key whose plan
includes Benzinga's transcripts, and for the live transcripts a call in the last 48 hours.
