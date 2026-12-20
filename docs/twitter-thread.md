# Twitter Thread

**1/7**
What does a swarm really add?

We compared three execution strategies in a small fictional Northstar benchmark:

• Neon Solo
• Neon Swarm
• Neon–Helium Swarm

Four tasks, fresh worktrees, three code tasks plus a UI track.

**2/7**
The result from repetition two is clear:

Neon Solo was fastest.

Average runtime across four tasks:

• Solo: 175 s
• Neon Swarm: 330 s
• Neon–Helium Swarm: 237 s

**3/7**
Across the three code tasks, Neon–Helium Swarm was about 18% faster than Neon Swarm.

It was still about 51% slower than Solo.

The faster swarm still did not beat a strong individual agent on throughput.

**4/7**
The difference was especially visible on UI work:

• Solo: 313 s
• Neon Swarm: 610 s
• Neon–Helium Swarm: 366 s

The first pilot UI run was stopped manually after exceeding the other UI runs.

That is a latency observation, with shared-provider contention still possible.

**5/7**
Using an explicit acceptance-based score, all three arms score 100/100.

Each arm passed 4/4 equally weighted visible tasks. Higher is better for this score. It is a task-level acceptance score, not a blind reviewer judgment.

**6/7**
Swarms also ran more visible verification tests on average.

What we could not measure reliably:

• complete input and output tokens
• reasoning tokens
• numeric quota units

Quota was only visible as a coarse, shared remaining percentage.

So we make no token or cost claims.

**7/7**
Conclusion:

Solo was fastest.
Neon–Helium was the stronger swarm.
The current swarm advantage is verification breadth.

Next step: hidden tests, blind UI evaluation, and complete provider telemetry.

https://github.com/DaSandner/northstar-agent-benchmark
