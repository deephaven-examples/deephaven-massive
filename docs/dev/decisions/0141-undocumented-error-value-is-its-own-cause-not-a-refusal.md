# 141. An error value Massive does not document is its own cause, never a refusal

Date: 2026-11-30

Status: accepted

## Question

Massive's snapshots answer a ticker they cannot serve with a row of `error` and `message` in
place of its data, and document two values: `NOT_FOUND`, read as `unavailable_symbols`, and
`NOT_ENTITLED`, read as `refused_symbols`. A user calls
`m.indices.snapshots(["I:SPX", "I:VIX"]).fetch()` and Massive answers `I:VIX` with
`{"error": "DELISTED", "message": "Ticker delisted."}`. The library listed it as
`refused_symbols` and, under `refused_symbols=RAISE`, raised `EntitlementError`, though
nothing said the plan refused it. What is such a value?

## Options

1. Keep reporting it as `refused_symbols`.
2. Give it its own cause and `dm.ErrorPolicy` setting, default `LOG`, quoting Massive's code
   and message, failing the table only under `RAISE`, with live checks that flag any such
   value and a refresh check against Massive's documentation.
3. Keep `refused_symbols`, but raise another error type under `RAISE`.
4. Report it under another existing cause.

And once a symbol gets such an answer: (a) fail it until it is re-added, as a refused symbol;
(b) read it again, as after a server error.

## Ruling

Option 2 with (b), decided by the owner in the coordinating chat session on 2026-11-30. A
value Massive does not document is never a refusal: it gets a cause and setting of its own,
`undocumented_errors`, `LOG` by default. A symbol with such an answer is read again, and
fails only once the answer has lasted `max_outage`. The integration tests do as much as they
can to find such values, and the refresh procedure checks Massive's documentation for newly
documented values.

## Reason

Filing such an answer as a refusal claims a reason Massive never gave, and a value the
library can't explain may be temporary.

## Consequences

A new setting, `on_error.undocumented_errors`, and a new `m.problems()` cause. A value
Massive starts to document must be added by name, which the refresh check enforces.

## Rule

`docs/configuration.md`, `on_error.undocumented_errors`; `docs/dev/spec-refresh.md`, the
answer-value step.
