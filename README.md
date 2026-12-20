# Agent Swarm Benchmark

A controlled benchmark for comparing three execution strategies on the same repository snapshot.

- `neon-solo`: one Neon agent
- `neon-swarm`: Neon coordinator with Neon workers
- `neon-helium-swarm`: Neon coordinator with Helium workers

The benchmark separates task material, public smoke tests, hidden acceptance tests, and result collection.

## Fairness rules

1. Every run starts from the same immutable Git commit.
2. Each run uses a fresh worktree and a fresh task copy.
3. Agents may read `benchmark/tasks/` and `benchmark/public-tests/`.
4. Agents must not read or modify `benchmark/hidden-tests/` or `benchmark/evaluator/`.
5. The evaluator runs only after the agent stops and records results outside the candidate worktree.
6. The evaluator never applies fixes to a candidate.

A separate repository or access-controlled checkout should contain `benchmark/hidden-tests/` and `benchmark/evaluator/` for production runs. They are present here as a local scaffold so the protocol can be reviewed.

## Pilot protocol

Run two repetitions of each arm across the three tasks in `benchmark/manifest.json`. Keep model, effort, tools, starting commit, timeout, and prompt fixed. Compare correctness first, then quality, wall time, and total tokens.

## Layout

```text
benchmark/
  manifest.json       task and arm definitions
  tasks/              task prompts given to agents
  public-tests/       smoke tests agents may use
  hidden-tests/       evaluator-only acceptance tests
  evaluator/          evaluator-only scripts
  runs/               machine-readable run records
```
