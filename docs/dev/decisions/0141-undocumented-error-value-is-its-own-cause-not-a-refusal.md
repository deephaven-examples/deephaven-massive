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

1. Keep reporting it as `refused_symbols`, with Massive's text quoted and a WARNING that the
   value is undocumented.
2. Give it its own cause and `dm.ErrorPolicy` setting, default `LOG`, quoting Massive's code
   and message, failing the table only under `RAISE`, with live checks that flag any such
   value Massive sends and a refresh gate that compares Massive's documentation with the
   values the library knows.
3. Keep the `refused_symbols` cause, but raise another error type under `RAISE`.
4. Report it under an existing cause other than `refused_symbols`.

## Ruling

Option 2, decided by the owner in the coordinating chat session on 2026-11-30. A value
Massive does not document is never a refusal: it gets a cause and setting of its
own, `LOG` by default; the integration tests do as much as they can to find such values,
and the refresh procedure checks Massive's documentation for new documented values.

## Reason

The owner called filing such an answer under a refusal a clear bug: a refusal is a reason
Massive never gave.

## Consequences

A new setting, `undocumented_errors`, and a new `m.problems()` cause. A symbol with such an
answer gets no rows until it is re-added, as a refused symbol does. A value
Massive starts to document must be added by name, which the refresh gate enforces.

## Rule

`docs/configuration.md`, `on_error.undocumented_errors`; `docs/dev/spec-refresh.md`, the
`answer-value` step.
