"""Tests of the plain Arrow rows of the live tests (`tests/_live/arrow_rows.py`)."""

from __future__ import annotations

import importlib.metadata
from typing import TYPE_CHECKING, Any

import pyarrow as pa
from deephaven import arrow as dh_arrow
from deephaven import empty_table

from tests._live.arrow_rows import plain_column, snapshot_rows

if TYPE_CHECKING:
    from collections.abc import Callable

    from deephaven.table import Table

# Deephaven 43 encodes a column of repeated values only from about 16 rows (42 sent every
# column plain), so these two sizes sit well past the threshold.
RUN_ROWS = 32
CYCLE_ROWS = 1_024


def runs() -> Table:
    # Timestamps that repeat in runs of ten.
    return empty_table(RUN_ROWS).update(
        ["Ts = epochNanosToInstant(1000L + (long)(i / 10))", "S = `AAPL`"]
    )


def cycle() -> Table:
    # Timestamps and text that cycle, so their values repeat out of order.
    return empty_table(CYCLE_ROWS).update(
        ["Ts = epochNanosToInstant(1000L + (long)(i % 3))", "S = i % 2 == 0 ? `AAPL` : `MSFT`"]
    )


def alternating_runs() -> Table:
    # Timestamps and text that alternate between two values in runs of ten, as a day's tickers
    # and bar times repeat in a table of several symbols.
    return empty_table(CYCLE_ROWS).update(
        [
            "Ts = epochNanosToInstant(1000L + (long)(i / 10) % 2)",
            "S = (long)(i / 10) % 2 == 0 ? `AAPL` : `MSFT`",
        ]
    )


def run_ends_of_dictionaries(column: pa.ChunkedArray) -> bool:
    outer = column.type
    return isinstance(outer, pa.RunEndEncodedType) and pa.types.is_dictionary(outer.value_type)


def test_the_tables_come_back_encoded_from_deephaven_43_and_plain_before() -> None:
    # Guards the tests below: if Deephaven changes its encoding they would test nothing, so the
    # encoding each version sends is stated, not skipped.
    major = int(importlib.metadata.version("deephaven-core").split(".")[0])
    run_ends = pa.types.is_run_end_encoded(dh_arrow.to_arrow(runs()).column("Ts").type)
    dictionaries = pa.types.is_dictionary(dh_arrow.to_arrow(cycle()).column("Ts").type)
    nested = dh_arrow.to_arrow(alternating_runs())
    both = [run_ends_of_dictionaries(nested.column(name)) for name in ("Ts", "S")]
    assert (run_ends, dictionaries, both) == ((major >= 43), (major >= 43), [major >= 43] * 2)


def test_encoded_timestamps_come_back_as_ints(
    table_rows: Callable[[Table], list[dict[str, Any]]],
) -> None:
    assert [r["Ts"] for r in table_rows(runs())] == [1000 + i // 10 for i in range(RUN_ROWS)]
    assert [r["Ts"] for r in table_rows(cycle())] == [1000 + i % 3 for i in range(CYCLE_ROWS)]


def test_encoded_text_comes_back_plain() -> None:
    rows = snapshot_rows(cycle())
    assert [r["S"] for r in rows] == ["AAPL" if i % 2 == 0 else "MSFT" for i in range(CYCLE_ROWS)]
    assert pa.types.is_string(plain_column(dh_arrow.to_arrow(cycle()).column("S")).type)


def test_run_ends_of_dictionaries_come_back_plain() -> None:
    rows = snapshot_rows(alternating_runs())
    assert [(r["Ts"], r["S"]) for r in rows] == [
        (1000 + i // 10 % 2, "MSFT" if i // 10 % 2 else "AAPL") for i in range(CYCLE_ROWS)
    ]


def ree(run_ends: list[int], values: pa.Array) -> pa.RunEndEncodedArray:
    return pa.RunEndEncodedArray.from_arrays(pa.array(run_ends, pa.int32()), values)


def dictionary(indices: list[int | None], values: pa.Array) -> pa.DictionaryArray:
    return pa.DictionaryArray.from_arrays(pa.array(indices, pa.int32()), values)


def test_each_nesting_of_the_encodings_comes_back_plain_in_every_chunk() -> None:
    # Run ends of dictionary values, the shape Deephaven 43 sends, and the reverse nesting, each
    # cut into chunks that start inside a run, so a decode that drops a chunk's offset misreads.
    text = pa.array(["AAPL", "MSFT"])
    runs_of_text = ree([2, 4, 6], dictionary([0, 1, None], text))  # A A M M - -
    text_of_runs = dictionary([1, 0, 2, None], ree([1, 3, 4], text.take([0, 1, 0, 1])))
    instants = pa.array([1000, 2000], pa.timestamp("ns"))
    runs_of_instants = ree([3, 5], dictionary([1, 0], instants))  # 2000 x3, 1000 x2
    cases = [
        (runs_of_text, ["AAPL", "AAPL", "MSFT", "MSFT", None, None], pa.string()),
        (text_of_runs, ["MSFT", "AAPL", "MSFT", None], pa.string()),
        (runs_of_instants, [2000, 2000, 2000, 1000, 1000], pa.int64()),
    ]
    for array, values, plain_type in cases:
        chunks = [array.slice(0, 1), array.slice(1, 2), array.slice(3)]
        column = plain_column(pa.chunked_array(chunks))
        assert (column.type, column.to_pylist()) == (plain_type, values)


def test_a_column_of_no_chunks_takes_its_plain_type() -> None:
    nested = pa.run_end_encoded(pa.int32(), pa.dictionary(pa.int32(), pa.timestamp("ns")))
    assert plain_column(pa.chunked_array([], nested)).type == pa.int64()


def test_a_plain_column_is_only_cast() -> None:
    small = empty_table(3).update(["Ts = epochNanosToInstant(1000L + i)", "N = i"])
    assert snapshot_rows(small) == [{"Ts": 1000 + i, "N": i} for i in range(3)]
