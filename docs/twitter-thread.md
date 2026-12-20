# Twitter Thread

**1/7**
What does a swarm really add?

We compared three execution strategies in a small benchmark on a fictional Northstar project:

• Neon Solo
• Neon Swarm
• Neon–Helium Swarm

Four tasks, fresh worktrees, three code tasks plus a UI track.

**2/7**
In repetition two, Neon Solo was fastest.

Average runtime across four tasks:

• Solo: 175 s
• Neon Swarm: 330 s
• Neon–Helium Swarm: 237 s

All three arms ran concurrently against a shared provider pool, so contention may have affected wall time.

**3/7**
Across the three code tasks, Neon–Helium Swarm took about 18% less time than Neon Swarm.

It still took about 51% more time than Solo.

The faster swarm did not beat a strong individual agent on throughput in this repetition.

**4/7**
UI runtimes were:

• Solo: 313 s
• Neon Swarm: 610 s
• Neon–Helium Swarm: 366 s

The first pilot UI run was stopped manually after exceeding the other UI runs.

This is a latency observation, not proof of general UI inferiority.

**5/7**
Using an explicit acceptance-based score, all three arms score 100/100.

Each arm reported passing 4/4 equally weighted visible tasks. Higher is better for this score.

It is an acceptance proxy, not a blind quality judgment.

**6/7**
Visible verification activity was higher on average for the swarm code runs.

But the checks differed by arm. The UI viewport evidence also varied, so those results are not perfectly like-for-like.

We could not measure complete tokens or numeric quota units.

**7/7**
Conclusion:

Solo was fastest in this repetition.
Neon–Helium was the faster swarm.
A quality advantage remains unproven.

Next step: hidden tests, blind UI evaluation, serialized runs, and complete provider telemetry.

https://github.com/DaSandner/northstar-agent-benchmark
