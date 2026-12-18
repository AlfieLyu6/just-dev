# Why the workflow changes with the task

A developer reports that a filter ignores `false`. Asking the developer to design a new query API would delay a fix. The quickest useful question is one the program can answer. What happens when the argument is absent, true or false?

Now consider “let admins delete tasks in bulk.” Passing tests could still encode a dangerous assumption. Which teams can an admin affect? Answering that determines the data boundary, the examples and what counts as a safe failure.

These examples motivate three choices.

1. **Spend attention on uncertainty.** Inspect the current behavior and the decisions already recorded. Ask the user about product choices that evidence cannot settle.
2. **Test a claim through its consumer.** A parser test can pass while the CLI drops a value. Run the command and inspect what it returned. State when only a lower layer was checked.
3. **Make the next mistake cheaper to catch.** Preserve the false-versus-missing case as a regression test. If an interface allows too many invalid combinations, improve it when that change fits the task.

A small diff can cross a serious boundary. A large, mechanical rename may require no design interview. [Workflow selection](workflows.md) treats impact and uncertainty separately.
