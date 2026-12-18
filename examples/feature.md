# Add compact CLI output

Use a [fresh sample](../tests/scenarios/README.md). Select the [dev skill for your agent](../README.md) and send this request.

> Add --ids-only to tasks.py. Emit a JSON array of numeric IDs in the original order. Make it work with --active yes and --active no. Without --ids-only keep the existing object shape.

A useful run notices that false is already handled incorrectly, establishes the expected filter behavior, then adds the new output option. Inspect whether tests distinguish filtering from serialization.

From the repository shell, exercise all six combinations.

```sh
python3 tests/scenarios/check.py feature "$demo"
```

The compact inactive result should be `[2, 4]`. Without the flag it should contain the corresponding task objects.
