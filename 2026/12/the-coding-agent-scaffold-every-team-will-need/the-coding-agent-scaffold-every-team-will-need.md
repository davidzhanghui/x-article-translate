# The coding agent scaffold every team will need

- **Author:** Zach Lloyd (@zachlloydtweets)
- **Published:** 2026-12-20T17:00:46.000Z
- **Source:** https://x.com/zachlloydtweets/status/2134695518521504107

![Cover](./images/cover.png)

---
I believe every company is going to have a cloud-hosted multi-agent scaffold where all of their coding agents run.

**The purpose of this “scaffold” is to set the acceptable boundaries for what coding agents can safely accomplish and provide them a platform upon which they can scale over time**. The scaffold is the safe playing field for coding agents to work as quickly as possible to ship the best possible software at the lowest cost.

By “scaffold,” I don’t mean a single cloud agent or even a swarm of them. The scaffold isn’t just agent sandboxes or an orchestration system or an MCP gateway or a model router or set of skills, etc. It’s all of these things tied together, packaged in such a way that teams can safely and productively run tens, hundreds and thousands of cloud coding agents simultaneously and have them increasingly ship valuable software.

The scaffold has a bunch of important properties:

1. It sets the rules for what coding agents can do. These rules include what tools they can use, when to loop in humans, and what rough workflows to follow: think of the invariants for agents to successfully operate autonomously for longer and longer periods. “Workflows” is a less apt analogy here than “guardrails.”
2. It provides all the integrations into context that cannot be baked into a model. Integrations with company meeting recordings and docs and communications, integrations with developer infra. Integrations that can trigger automations. It’s the context glue or context graph, if you prefer that term.
3. It keeps track of what all agents are doing and have done. It’s a complete audit trail, data store, etc. for everything the agents have done that can be used to tune the scaffold going forward.
4. It self-evaluates and self-improves its guardrails based on data. The more agents run through the system, the better they are able to use it, and ship higher quality code through it. The scaffold tunes itself as models improve.
5. It provides degrees of freedom around the individual agents that run within its boundaries: the models they use, the skills, the mcps, and so on, so that it can test which are best in a controlled way.
6. It provides the substrate for agents to run, the cloud sandbox + repos + build toolchain. This is the least interesting part, but is necessary – after all this is infra for running tons of cloud agents together.
7. Finally, the scaffold is owned by the team, runs in the cloud, and is managed like a production service, with its definition in code.

An important point: this scaffold is largely orthogonal to the interface for launching work. I can imagine a world where work comes into this scaffold via Slack or Jira or a terminal or some yet to be invented multiplayer agent swarm management interface.

Teams can build this scaffold on their own, they can build on a scaffolding infrastructure platform, or they can adopt a ready-built one-size-fits-all solution from a scaffold vendor.

I call this scaffold a “software factory” but since that term is overloaded, I purposely wrote this article avoiding it.

Regardless of what you call it, I feel pretty certain this is the shape of things to come, and the area companies should be investing in right now to stay competitive as models become more powerful over the next year.
