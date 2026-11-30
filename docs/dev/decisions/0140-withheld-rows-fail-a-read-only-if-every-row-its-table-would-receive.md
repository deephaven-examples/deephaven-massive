# 140. A read fails for withheld rows only when they are every row its table would receive

Date: 2026-11-30

Status: accepted

## Question

A `history()` of `ESH5` and `NQH5` read `ESH5`'s first session whole and failed its second,
and no `NQH5` row could be read: an empty table, and no error. A daily-bar `history()` of a
watchlist that filled a missing Friday from REST, read over the whole week, failed `XYZ`
for an unreadable Tuesday bar its table would never hold. Which rows decide whether a read,
or one symbol of it, fails because its rows were withheld?

## Options

1. Every row Massive sent inside the call's window, as pull request #716 chose: a failed
   symbol's rows and REST rows of a day the flat files serve count.
2. Only the rows the table would receive: those of symbols that did not fail, on the days
   each source serves.

## Ruling

Option 2, decided by the owner in the coordinating chat session on 2026-11-30, for issues
#869 and #872. A read, or one symbol of a watchlist read, fails because its rows were
withheld only when they are every row its table would receive. A failed symbol's rows, and a
REST row of a day the flat files serve, count neither way, and such a REST row is not listed
in `m.problems()`. This reverses the choice pull request #716 made.

## Reason

The owner gave none beyond accepting the recommendation: an empty table with no error hides
that nothing could be used, and a row no table would hold is no problem of that table.

## Consequences

A read of symbols in code can now fail where it returned an empty table. A REST row withheld
on a day the flat files serve leaves `m.problems()`. A row whose time can't be read still
counts, since it can't be given a day.

## Rule

`docs/configuration.md`, "Problems that fail the whole table" and "Symbols that fail".
