# Frozen run protocol

1. Commit the task repository and record the commit SHA in the run manifest.
2. Create one fresh worktree per `(task, arm, repetition)`.
3. Copy only the task prompt and public tests into the agent-visible area.
4. Start the agent with the same prompt, tool permissions, model effort, and timeout.
5. Record coordinator and worker token usage separately, then sum them for `tokens_total`.
6. Stop the run at the fixed timeout. Do not repair the candidate before evaluation.
7. Run hidden acceptance tests from the evaluator checkout.
8. Store raw telemetry and the evaluator result in `benchmark/runs/`.
9. Remove model and arm labels from artifacts before blind review.
10. Review the final diff with a fixed 0–5 rubric and record disagreements.

A run is invalid if the agent changes hidden tests, evaluator code, the task prompt, the starting commit, or the test environment.

## Repetition 2 telemetry

Record one JSON object per `(task, arm, repetition)` using `benchmark/telemetry-schema.json`. Never estimate tokens or quota. If Antigravity does not expose a value, set the corresponding status to `unavailable`, keep the value `null`, and name the attempted source in `source`. Wall time is measured from the first delegated-run start to the terminal result, in UTC.
