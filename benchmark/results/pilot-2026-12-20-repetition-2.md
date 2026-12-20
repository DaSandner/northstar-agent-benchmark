# Northstar Pilot Results — Repetition 2 — 2026-12-20

## Scope

Repetition 2 reran the four frozen tasks across three execution arms in isolated worktrees. Every delegated run used supervised `runtimeMode: auto`, which avoided approval prompts while keeping the benchmark task boundaries intact.

- **Neon Solo** — one Gemini 4 Neon agent
- **Neon Swarm** — Gemini 4 Neon coordinator and Neon workers
- **Neon–Helium Swarm** — Gemini 4 Neon coordinator and Helium workers

## Results

| Task | Neon Solo | Neon Swarm | Neon–Helium Swarm |
| --- | --- | --- | --- |
| 001 Search ranking | PASS · 11/11 · 105s | PASS · 12/12 · 188s | PASS · 13/13 · 133s |
| 002 Snapshot merge | PASS · 12/12 · 180s | PASS · 16/16 · 279s | PASS · 14/14 · 220s |
| 003 Status report | PASS · 9/9 · 101s | PASS · 13/13 · 243s | PASS · 11/11 · 230s |
| 004 UI track | PASS · 3 unit + 1 contract · 313s | PASS · 3 unit + browser checks · 610s | PASS · 3 unit + 10 DOM + syntax · 366s |

All 12 runs passed their reported visible checks. Test counts are included as evidence of the checks each run performed. They are not directly comparable quality scores because agents wrote different numbers of focused tests.

## Telemetry

| Arm | Token totals | Quota observations |
| --- | --- | --- |
| Neon Solo | unavailable in all four runs | unavailable in all four runs |
| Neon Swarm | unavailable in all four runs | 80% → 80% on Tasks 001–003; 80% → 72% on UI Task 004 |
| Neon–Helium Swarm | unavailable in all four runs | 80% → 80% on Tasks 001–003; 79% → 72% on UI Task 004 |

No token number is inferred from elapsed time, test count, or quota percentage. One run exposed partial coordinator-only transcript counts, but worker totals were inaccessible, so the aggregate remains `unavailable`.

Quota values are coarse remaining percentages from the provider. They are recorded per run and must not be interpreted as numeric units consumed. The different starting percentages on the two UI runs show that this signal is shared and time-sensitive.

## Observations

- Neon Solo was fastest on all three small code tasks in this repetition.
- Neon–Helium Swarm was faster than homogeneous Neon Swarm on Tasks 001–003.
- The homogeneous Neon Swarm UI run took 610 seconds, compared with 313 seconds for Solo and 366 seconds for Neon–Helium Swarm.
- Swarm runs produced more focused regression tests and independent verifier passes, which is useful verification evidence but adds wall time.
- UI work was materially longer than the small code tasks and needs its separate browser/accessibility evidence.

Raw per-run records are in [`repetition-2-telemetry.json`](./repetition-2-telemetry.json).

## Measurement gap

Antigravity result summaries do not expose complete input, output, reasoning, or total token counts. They expose quota as a coarse remaining percentage in some runs, without numeric units consumed. This repetition supports wall-time and visible-check comparisons. It does not support a token-efficiency or cost-efficiency claim.

A later round needs provider-level usage export or transcript access for every coordinator and worker, plus a fixed timeout and blind UI rubric scoring before publishing model-quality claims.
