# 154. Does Massive refuse the combined index flat files to a key whose plan includes only some feeds?

Date: 2026-12-29

Status: open

Unknown: whether a key whose plan includes one index feed, such as Cboe Main, may still read the
combined `us_indices/...` files. Massive's flat-file overview says business users "subscribe to
each index feed separately and download from that feed's folder", and that the combined folder "is
deprecated for business plans, and business access to it will be removed". It does not say when.

Meanwhile a `history()` that leaves `feeds` out and reads flat files (`m.indices.values()`, or the
1-minute and 1-day bars of `m.indices.bars()`) reads the combined ones. When Massive refuses them and no other source can serve the call, the
error carries Massive's answer and says to name the plan's feeds with `feeds`. The library never
switches to the feeds' files by itself. If Massive refuses such keys, reading every feed the plan
includes would serve them without the argument.

Settled by `test_which_index_files_the_key_may_read` in
`tests/namespaces/test_indices_integration.py`, on a key whose plan includes some feeds and not
others. It reads the start of the combined day file and of each feed's, and records which Massive
refuses. On 2026-12-29 a key that Massive refused none of these files gave no answer.
