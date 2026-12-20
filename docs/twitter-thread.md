# X Post & Short Thread

![Average runtime across 4 agent tasks](assets/twitter-card.png)

*Upload `docs/assets/twitter-card.png` (2400×1520) on Post 1.*

**1/3**
"Should you run an agent swarm for everyday coding tasks?"

We tested the same 4 tasks three ways.

Solo beat both swarms on speed.

Neon–Helium was the faster swarm (237s vs 330s), mostly because a homogeneous Neon swarm hit 610s on the UI task.

**2/3**
All 12/12 runs passed visible checks, and the swarms wrote more verification tests.

That is not proof of higher quality yet — we did not run hidden acceptance tests or blind scoring, and runs launched concurrently on a shared provider.

**3/3**
Takeaway so far:

Start with a strong solo agent for scoped tasks. Use a heterogeneous swarm (strong coordinator + fast workers) when extra verification is worth the time.

Full writeup & raw data:
https://github.com/DaSandner/northstar-agent-benchmark/blob/main/docs/blogpost.md
