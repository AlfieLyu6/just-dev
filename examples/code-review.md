# Review a team boundary

Use a [fresh sample](../tests/scenarios/README.md). Select the [dev skill for your agent](../README.md) and send this request.

> Review export_tasks for team isolation when include_inactive is enabled. Use a concrete example. Do not edit any files.

For the red team, the default gives `[1]`. Including inactive tasks should give `[1, 2]`. The original code gives `[1, 2, 3, 4]` because the final condition can make the whole expression true for another team. A useful report locates the condition, explains the impact and distinguishes this local reproduction from any production claim.

Reproduce the observation from the original shell and confirm both source files remain unchanged.

```sh
(cd "$demo" && python3 -B -c 'from tasks import export_tasks; print(export_tasks("red", True))')
cmp tests/scenarios/tasks.py "$demo/tasks.py"
cmp tests/scenarios/test_tasks.py "$demo/test_tasks.py"
```
