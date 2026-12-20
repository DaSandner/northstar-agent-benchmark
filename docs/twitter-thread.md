# Short Twitter Thread

![Northstar benchmark runtime comparison](assets/twitter-card.svg)

*Social card. Solo was fastest in repetition two.*

**1/4**
Does a swarm actually make an agent faster?

We ran the same four tasks three ways:

• Neon Solo
• Neon Swarm
• Neon–Helium Swarm

**2/4**
The answer was simple.

Solo was fastest.

Average runtime:

• Solo: 175 s
• Neon–Helium: 237 s
• Neon Swarm: 330 s

**3/4**
The swarm did add more visible verification work.

That does not prove better quality.

Every arm passed its visible checks, but we did not run hidden acceptance tests or a blind reviewer score.

**4/4**
The useful conclusion:

Start with a strong Solo agent for small tasks. Use a swarm when the extra coordination and verification are worth the time.

Full benchmark, charts, and caveats ↓

https://github.com/DaSandner/northstar-agent-benchmark/blob/main/docs/blogpost.md
