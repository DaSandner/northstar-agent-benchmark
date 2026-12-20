# Agent Swarm Benchmark

A controlled benchmark using the fictional `Northstar` project under `fictive-project/`. No production repository, personal data, network access, or external credentials are involved.

The three arms are:

- `neon-solo`: one Neon agent
- `neon-swarm`: Neon coordinator with Neon workers
- `neon-helium-swarm`: Neon coordinator with Helium workers

Each arm receives the same frozen task prompt and starts from the same baseline commit.

## Layout

```text
fictive-project/       fictional target repository
benchmark/
  manifest.json         arms and task definitions
  tasks/                prompts given to agents
  public-tests/         visible smoke tests
  hidden-tests/         evaluator-only test area
  evaluator/            evaluator-only scripts
  runs/                 machine-readable records
```

The baseline tests for Northstar pass before the task-specific changes begin. Hidden tests must be kept in a separate evaluator checkout during real runs.
