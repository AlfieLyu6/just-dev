# Fix a dropped boolean

Use a [fresh sample](../tests/scenarios/README.md). Select the [dev skill for your agent](../README.md) and send this request.

> Fix the CLI so that --active no returns only inactive tasks. Preserve the behavior of yes and of omitting the flag.

On the original fixture, the two existing unit tests pass even though the CLI returns all four IDs for `no`. Look for a new failing test before the fix and a check of the real CLI after it. No business decision is missing.

Run from the original repository shell with the sample path still in `$demo`.

```sh
python3 tests/scenarios/check.py bug-fix "$demo"
(cd "$demo" && python3 -B -m unittest -v)
```

Expected IDs are `[1, 2, 3, 4]` by default, `[1, 3]` for yes and `[2, 4]` for no. A test that only exercises the default misses the regression.
