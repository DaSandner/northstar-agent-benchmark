# Northstar Agent Benchmark

Northstar is a fictional project used to compare three agent execution strategies under controlled conditions.

## Current pilot

The pilot has four tasks across two tracks.

| Task | Track | Focus |
| --- | --- | --- |
| 001 | Code | Search ranking |
| 002 | Code | Idempotent snapshot merge |
| 003 | Code | Status reporting |
| 004 | UI | Responsive dashboard and accessibility |

The model arms are Neon Solo, Neon Swarm, and Neon with Helium workers. Every run starts from the same commit, uses a fresh worktree. The current pilot reports visible checks only. Hidden evaluator tests are planned but were not run.

## Status

The repository currently contains the frozen benchmark design and baseline project. The first pilot results are available in [pilot-2026-12-20](../benchmark/results/pilot-2026-12-20.md). Repetition 2 results are available in [pilot-2026-12-20-repetition-2](../benchmark/results/pilot-2026-12-20-repetition-2.md). UI scores remain separate from code correctness scores. The [publication-ready blogpost](blogpost.md) and [Twitter thread](twitter-thread.md) summarize the comparison and its limits.

See the [full protocol](../benchmark/PROTOCOL.md), [task manifest](../benchmark/manifest.json), and [task prompts](../benchmark/tasks/).
