"""Plain Arrow columns for the tests: decode what Deephaven encodes, and cast instants to ints.

Deephaven 43 sends `deephaven.arrow.to_arrow` a column whose values repeat in runs as
`run_end_encoded`, one whose few distinct values repeat out of order as `dictionary`, and one
whose few distinct values repeat in runs as both, a `run_end_encoded` column of `dictionary`
values, while Deephaven 42 sent every column plain. pyarrow decodes neither encoding while the
other sits inside it, so `plain_column` takes the encodings apart from the inside out. It turns
any column into the plain column with the same values, and an instant into `int` nanoseconds
since the epoch, so a test reads the same rows whichever encoding it gets. `tests/conftest.py`
builds the `table_rows` fixture on `snapshot_rows`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import pyarrow as pa
import pyarrow.compute as pc
from deephaven import arrow as dh_arrow

if TYPE_CHECKING:
    from deephaven.table import Table


def plain_column(column: pa.ChunkedArray) -> pa.ChunkedArray:
    """Return a column decoded to its plain values, with instants as epoch nanoseconds.

    Args:
        column: A column of `deephaven.arrow.to_arrow`, plain or encoded, in any nesting of
            run-end and dictionary encodings.

    Returns:
        The column with the same values, never run-end encoded or dictionary encoded, and a
        timestamp column cast to `int64`.
    """
    column = pa.chunked_array([_plain(chunk) for chunk in column.chunks], _plain_type(column.type))
    return column.cast(pa.int64()) if pa.types.is_timestamp(column.type) else column


def _plain(array: pa.Array) -> pa.Array:
    """Return an array decoded to its plain values, its encoded values decoded first.

    Args:
        array: One chunk of a column, plain or encoded, possibly a slice of a longer array.

    Returns:
        The array's values in order, neither run-end nor dictionary encoded.
    """
    if isinstance(array, pa.RunEndEncodedArray):
        # The run ends and values are the whole parent's, so the rebuilt array is cut back to
        # this slice before decoding.
        whole = pa.RunEndEncodedArray.from_arrays(array.run_ends, _plain(array.values))
        return pc.run_end_decode(whole.slice(array.offset, len(array)))
    if isinstance(array, pa.DictionaryArray):
        return _plain(array.dictionary).take(array.indices)
    # Arrow has no other encoding of a whole array, so any other array is already plain.
    return array


def _plain_type(arrow_type: pa.DataType) -> pa.DataType:
    """Return the type of a column's plain values, under every encoding it is nested in.

    Args:
        arrow_type: The column's type, plain or encoded.

    Returns:
        The value type with every run-end and dictionary encoding taken off.
    """
    if pa.types.is_run_end_encoded(arrow_type) or pa.types.is_dictionary(arrow_type):
        return _plain_type(arrow_type.value_type)
    return arrow_type


def snapshot_rows(table: Table) -> list[dict[str, Any]]:
    """Return a table's rows as dictionaries, every instant as epoch nanoseconds.

    Args:
        table: The Deephaven table to read.

    Returns:
        One `{column: value}` dictionary per row, with plain values.
    """
    data = dh_arrow.to_arrow(table)
    columns = [plain_column(column) for column in data.columns]
    rows: list[dict[str, Any]] = pa.table(columns, names=data.column_names).to_pylist()
    return rows
