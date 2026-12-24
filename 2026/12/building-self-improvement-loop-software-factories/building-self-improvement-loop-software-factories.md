# Building the self-improvement loop for software factories

- **Author:** Warp (@warpdotdev)
- **Published:** 2026-12-23T17:46:41.000Z
- **Source:** https://x.com/warpdotdev/status/2135794237148922335

![Cover](./images/cover.jpg)

---
*Originally published September 2026*

We’ve made it really easy to [build a functioning software factory](https://warp.dev/factories): connect your repos, attach an issue backlog, and turn on an automation to start work.

But the truth is, automation was never the hard part. The challenging part is building a system that grows *with* you, and learns and adapts to the way your team works. There are a few components to this.

First, we’ve learned that the way teams want their agentic teammates (foremen, if you will) to operate varies greatly. Everyone has their own preferences on how they want agents to write code, communicate, and work. Most of this is hard to define up front; in an ideal world, you want your team’s standards to be inferred and integrated into your factory over time. Every nudge you give your agents, every review you leave, should flow into concrete improvements to your software factory.

There are also some commonalities in how teams want their agents to operate. We want agents to be efficient; it’s very common for coding agents to get stuck in doom-loops that end up wasting time and tokens. We also want agents to be compliant. It’s equally common for agents to ignore human guidance. In an ideal world, we track when these failure modes are hit, and make changes to mitigate them.

Doing this used to be painfully manual. At one point, we had an internal Slack channel where folks would post their gripes with agents and we’d try to resolve them with skill/prompt updates.

![Figure 1](./images/figure-01.jpg)

This was crude, so we decided to build a feature around it.

That feature is called self-improvement, and it’s available by default in all Warp Factories. Here’s how you can create a functioning self-improvement loop in your factory.

## Scorers - our evals for agent quality

Start by deciding what you actually want to improve.

Are your agents taking too long to complete tasks? Producing overly verbose output? Writing code that doesn’t match your team’s standards around testing, complexity, or maintainability?

Scorers give you a way to enumerate the axes upon which self-improvement should run. They’re defined via the same file-based format upon which the rest of your factory operates, and take in a few inputs:

1. What stages of the factory do you want to evaluate? For context, Factories come with a series of stages that describe the development lifecycle (by default, we include triage, spec, implementation, and code review).
2. What outcomes should the scorer recognize? Define a set of classification labels and assign each one a score from 0 to 1. For example, a scorer might classify a run as “clean” (1.0), “contains unnecessary comments” (0.7), or “introduces needless complexity” (0.3).
3. Which outcomes should count as passing? Set a pass threshold that separates acceptable runs from failures. For example, with a threshold of 0.8, only runs classified as “clean” would pass; runs scored 0.7 or below would fail. Failures are aggregated and sent to a dedicated ‘self-improvement’ agent that proposes fixes to the skills and configuration driving your factory (more on this later).
4. What percentage of your runs do you actually want to score? You probably don’t need to grade 100% of your runs, just a representative subset. We default to 25%.

Below is the “efficiency” scorer we use in our own software factory. It judges agent runs for unnecessary steps/waste, like re-reading something already loaded into context or needing extra cycles to get to the right solution. We grade our implementation agent from highly inefficient to highly efficient, with a strict pass threshold of 1.0. Less efficient runs are flagged for review by a self-improvement agent.

![Figure 2](./images/figure-02.jpg)

Warp Factories come built-in with the same set of scorers that we use internally: code quality, efficiency, and task/procedure compliance. Once you’ve configured a set of scorers, they start to run on real tasks that flow through your factory.

![Figure 3](./images/figure-03.jpg)

After a run completes, we decide whether it’s worth scoring (based on the authoring agent, and the sampling rate you’ve defined). If it is, we spin up a cloud agent that scores the conversation with the full turn-by-turn and tool calls as context, grading it against the rubrics you’ve defined. In the end, it outputs a classification that’s either passing or failing, along with reasoning from its judgment. Scores and reasoning live on a dedicated ‘Scorers’ page in the Factories UI.

![Figure 4](./images/figure-04.jpg)

## Self-improvement

Scorers lay a good foundation: they tell you how well your runs are performing in aggregate.

But measuring this alone isn’t enough; what we really want is a system that ingests failures, identifies root causes, and autonomously improves your software factory to prevent them. Warp Factories accomplish this via scheduled automation (under the hood, this uses the same [automation framework](https://docs.warp.dev/factories/automation-filters/) we expose for all factories). Every few hours, it will:

1. Check for new, unprocessed scorer failures.
2. If failures exist, batch them up into a self-improvement agent run that triages failures, searches through transcripts for evidence of *why* that failure occurred, and proposes fixes to the skills and configuration driving your factory.

In the end, if this ‘analysis’ step finds changes worth making, it proposes a diff for your review. For Warp-managed Factories, these are review branches, and for Github-managed factories, these are PRs. Changes outputted by self-improvement live on a dedicated tab on the Factories UI:

![Figure 5](./images/figure-05.jpg)

We’ve self-improved the self-improvement agent itself to avoid common LLM-isms with prompt/skill updates. The most common failure we bar against: agents should not pile on addendums. They should look at the skill holistically and make *redrafts,* not additions. Agents also should not shy away from removing outdated or overwritten guidance, and maintain the code quality standards we set for skill changes across all internal surfaces.

Suggestions made by self-improvement are built to minimize time spent in review. Each diff comes with context around the scorers being improved, failed runs being addressed, evidence behind changes, and expected effects, with a standardized format meant to quickly load context and make changes trivial to merge in.

![Figure 6](./images/figure-06.jpg)

We’ve shipped a number of improvements to our factory using this agent, including:

- Reducing token burn in our message-passing system for orchestration by preventing subagents from sending no-op messages to their orchestrator.
- Fixing broken references to skills that we hadn't realized were absent in the agent’s environment. Agents love to hide whenever they’ve routed around problems!
- Requiring agents to use the DOM and computed styles to frame visual captures, after our Efficiency scorer caught an agent spending 275 computer-use actions iteratively screenshotting and zooming to verify a one-line CSS fix.
- Adding a “Design” dimension to our code quality guidance after our Code Quality scorer found agents reshaping shared abstractions around one-off use cases.
- Requiring agents dispatched from Slack to report a “heartbeat” every so often, based on internal feedback.
- Ensuring orchestrators route questions and implementation tasks to their respective subagents (triage and implementation) rather than handling them directly - which led to context rot and broke our specialization guarantees.

Today, we have a functioning self-improvement loop that optimizes our factory along the axes that we care about, and ensures that user feedback is bubbled up into concrete improvements. The best part? Most of this has been done on auto-pilot.

## Future roadmap

It's been a few months since we first introduced this system. Since then, we've uncovered a few pieces to improve on based on your feedback:

- **Visibility of self-improvement suggestions:** It's easy for self-improvement PRs to stack up without a clear owner. We've added code owners as a first-class feature to address this, integrating with Warp Factories' own notifications to tag reviewers when a new PR is published.
- **Customization of the self-improvement agent:** We used to have a single prompt for the self-improvement agent, but quickly realized that teams may want this agent to pay closer attention to certain signals or code architecture details. So, we've made the self-improvement agent configurable from your factory definition.
- **Expanding the scope of what self-improvement agents will modify:** We scoped the initial self-improvement agent to skills, which was useful for low-hanging fruit. Now, we've seen the value of letting this agent modify the factory more deeply, including [stages of work an agent takes on](https://docs.warp.dev/factories/blueprints/), and the code architecture itself to guide agents to better patterns. We'll be exploring these improvements in future versions.

If you’d like to give self-improvement a try, [get started with Warp Factories](https://www.warp.dev/factories/request-access) or learn more [via our docs](https://docs.warp.dev/factories/measure-and-improve/#configure-and-review-self-improvement).
