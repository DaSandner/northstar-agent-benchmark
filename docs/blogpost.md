# What Does a Swarm Really Add?

## A controlled comparison of Neon Solo, Neon Swarm, and Neon–Helium Swarm

Swarms promise more parallelism, more verification, and better results. That sounds plausible. On small tasks, coordination can also cost more time than it saves.

We examined that tension in a small fictional benchmark. The goal was not to identify the best model in general. We measured how three execution strategies behaved under the same task conditions.

## The result up front

**Neon Solo was fastest in this repetition. Neon–Helium Swarm was the faster swarm. The swarm's extra effort appeared as more verification work, but not yet as a demonstrated quality gain.**

This result describes this benchmark. It is not a general ranking of agent systems.

## Benchmark setup

We used a fictional project called Northstar with four frozen tasks.

- Three tasks covered code work
- One task covered a responsive UI track
- Every run started in a fresh worktree
- The UI task specified 1280×800 and 390×844 target viewports. Recorded verification methods varied by arm
- The second repetition included twelve runs

We compared three arms.

![Northstar benchmark structure](assets/benchmark-setup.svg)

*Figure 1. Each task ran from the same frozen setup in an isolated worktree.*

- **Neon Solo** with one Gemini 4 Neon agent
- **Neon Swarm** with a Neon coordinator and Neon workers
- **Neon–Helium Swarm** with a Neon coordinator and Helium workers

All twelve runs reported passing visible checks. These were arm-specific checks, not hidden evaluator results. The candidates stayed in isolated worktrees. Visible test counts came from each run and therefore do not form a common quality score.

## The runtimes

![Average runtime by execution arm](assets/runtime-comparison.svg)

*Figure 2. Average runtime in seconds for repetition two. Lower is faster.*

| Arm | Code tasks on average | UI task | All four tasks on average |
| --- | ---: | ---: | ---: |
| Neon Solo | 129 s | 313 s | 175 s |
| Neon Swarm | 237 s | 610 s | 330 s |
| Neon–Helium Swarm | 194 s | 366 s | 237 s |

The code figures average the three code tasks. The UI track remains separate because browser verification and responsive work represent a different type of workload.

![Northstar evidence scorecard](assets/scorecard.svg)

*Figure 3. Acceptance-based quality score and observed verification activity. Higher is better for the score.*

Neon Solo was fastest on all four tasks in the second repetition. Neon–Helium Swarm took about 18 percent less time than homogeneous Neon Swarm on the code tasks. It was still about 51 percent slower than Solo on those tasks.

The Neon Swarm UI run took 610 seconds. Neon Solo took 313 seconds and Neon–Helium Swarm took 366 seconds. The homogeneous Neon UI run was stopped manually in the first pilot after exceeding the other UI runs' duration. Together, these observations indicate a latency observation, with shared-provider contention as another possible contributor.

## What holds across the two repetitions

Absolute runtimes varied between repetitions. Neon Swarm was still the slowest completed arm on all three code tasks in both rounds. Solo and Neon–Helium Swarm exchanged places on individual tasks. That supports a cautious conclusion about coordination overhead. It does not establish a universal winner between Solo and Hybrid.

The second Neon Swarm UI run completed successfully, but took 610 seconds. The first UI timeout and this runtime should be documented as an operational risk. They do not prove general UI inferiority for the model.

## General quality score

To include a general score without fabricating a reviewer assessment, we define a provisional acceptance-based quality score. The four tasks receive equal weight. A task passes when its reported visible acceptance checks pass.

All three arms completed 4 of 4 visible task runs successfully. Under this explicit definition, every arm scores **100/100**. Higher is better for this score.

This score measures visible acceptance coverage. It is not a nuanced quality judgment. The benchmark did not collect a blind reviewer score, so quality remains unmeasured beyond visible acceptance. The visible code-test averages show verification breadth, while the score shows task-level acceptance.

## What the swarm did add

The swarm runs produced more focused regression tests and ran independent verifier steps. Across the three code tasks in repetition two, the visible test counts averaged 13.7 for Neon Swarm and 12.7 for Neon–Helium Swarm. Neon Solo averaged 10.7.

That suggests more verification effort. It is not direct evidence of higher quality. Agents write different numbers of tests. Visible tests also do not replace hidden acceptance tests or independent evaluation.

## What we could not measure yet

Complete input, output, and reasoning token counts were unavailable for the coordinator and worker runs. Coarse quota remaining values were available in some runs.

- Neon Swarm UI reported 80 percent at the start and 72 percent at the end
- Neon–Helium Swarm UI reported 79 percent at the start and 72 percent at the end

These values are a time-sensitive, shared provider signal. They do not represent numeric consumption units. The benchmark therefore supports runtime and visible-verification comparisons. It does not support reliable claims about token efficiency or cost.

## Our interpretation

In this setup, a swarm was a verification pattern with additional time overhead. It was not an automatic speed improvement.

The homogeneous swarm was slowest on small, clearly bounded tasks. The hybrid swarm reduced that disadvantage while still trailing the Solo agent. The most plausible explanation is coordination overhead from task assignment, questions, integration, and verification. This benchmark does not yet measure those overhead components separately.

For small tasks with a clear change surface, these results support starting with a strong Solo agent. Targeted review was not tested as a separate arm. For larger or riskier tasks, a swarm's additional verification effort may still be worthwhile when the task has enough parallelism and the cost of errors is high enough.

## What the next benchmark needs

The next round should add three things.

1. Provider-level token exports for every coordinator and worker
2. Hidden acceptance tests that the executing agent cannot inspect
3. A blind UI evaluation using the same rubric for all three arms

Only then can we assess whether a swarm's additional verification work justifies its cost in tokens, quota, and runtime.

## Conclusion

For this small fictional benchmark, the preliminary summary is:

- **Solo was fastest.**
- **Neon–Helium was the stronger swarm approach.**
- **The visible swarm advantage was verification breadth, not throughput.**
- **Token and cost claims require better provider telemetry.**

All twelve repetition-two runs were launched within roughly 67 seconds against a shared provider pool, so concurrency may have affected wall time. The next useful step is not a larger claim. It is another measurement round with complete telemetry, hidden tests, and a blind UI evaluation.

---

*Methodology and raw data are available in the [Northstar repository](https://github.com/DaSandner/northstar-agent-benchmark).*
