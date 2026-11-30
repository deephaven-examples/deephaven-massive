# 140. A read fails for withheld rows only when they are every row its table would receive

Date: 2026-11-30

Status: accepted

## Question

A `history()` of `ESH5` and `NQH5` read `ESH5`'s first session whole and failed its second,
and no `NQH5` row could be read: an empty table, and no error. A daily-bar `history()` of a
watchlist, filling a missing Friday from REST over the whole week, failed `XYZ` for an
unreadable Tuesday bar its table would never hold. Which rows decide such a failure?

## Options

1. Every row Massive sent inside the window, as pull request #716 chose, a failed symbol's
   rows and REST rows of the files' days included.
2. Only the rows the table would receive.

## Ruling

Option 2, for `fetch()` and `history()`, of symbols in code, `dm.ALL`, or a watchlist. Such a
read fails because its rows were withheld only when they are every row its table would
receive; one symbol of a watchlist read fails only when they are every row the table would
receive for that symbol. A failed symbol's rows, and a REST row of a day the flat files serve,
count neither way, and such a REST row is not listed in `m.problems()`. A row whose time can't
be read still counts, since it can't be given a day. `poll()` and streams keep their own
rules. This reverses the choice pull request #716 made. Decided by the owner in the
coordinating chat session on 2026-11-30, for issues #869 and #872.

## Reason

An empty table with no error hides that nothing could be used, and a row no table would hold
is no problem of that table.

## Consequences

A read of symbols in code can now fail where it returned an empty table. A REST row withheld
on a day the flat files serve leaves `m.problems()`.

## Rule

`docs/configuration.md`, "Problems that fail the whole table" and "Symbols that fail".
