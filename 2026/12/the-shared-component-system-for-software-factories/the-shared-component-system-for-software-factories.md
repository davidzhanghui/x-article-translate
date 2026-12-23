# The shared component system for software factories

- **Author:** Warp (@warpdotdev)
- **Published:** 2026-12-22T18:26:56.000Z
- **Source:** https://x.com/warpdotdev/status/2135441975000314037

![Cover](./images/cover.jpg)

---
Today, we’re extending the [Open Factory Spec](https://www.warp.dev/blog/introducing-the-open-factory-spec-an-open-specification-for-software-factories) with **Shared Factory Components**. Building on our initial release of Warp-maintained blueprints and workers, individuals and organizations can now publish and maintain their own reusable, versioned factory infrastructure.

A software factory encodes an organization’s engineering knowledge: how work is planned, how agents operate, how software is reviewed, and how quality is measured.

As more teams adopt factories, improvements to that knowledge should benefit the broader organization. A better review worker, a more effective model routing strategy, or a refined development blueprint becomes more valuable with every factory that uses it.

## A shared foundation for your factories

Our [initial Factory Components release](https://www.warp.dev/blog/package-management-for-factory-components) introduced Warp-hosted blueprints and workers, allowing teams to inherit improvements from Warp.

Shared Factory Components brings that same approach to components you maintain. You can publish blueprints, settings, workers, runners, routers, automations, scorers, and skills in your GitHub, GitLab, or Azure DevOps repositories.

![Figure 1](./images/figure-01.jpg)

A platform team might maintain a development blueprint, security review worker, and evaluation criteria used across the organization. When that team improves a component, factories referencing it can inherit the update.

Rather than replicating changes across independent configurations, teams can invest in a shared foundation whose benefits grow with adoption.

![Figure 2](./images/figure-02.jpg)

## Reuse without giving up control

Teams can also extend and customize shared factory components for their own work. Today, we support extending [the factory blueprint](https://docs.warp.dev/factories/blueprints/) to define new stages of work, and [factory workers](https://docs.warp.dev/factories/factory-agents/configuration/) to configure the agents themselves (e.g. model selections, [runners](https://docs.warp.dev/factories/runners/), and available tools).

For example, a mobile development team might reuse a shared engineering pipeline with their backend team, extending it to use a macOS runner for testing and add new factory stages for end-to-end iOS verification.

Teams can [import individual components or group related definitions into bundles](https://docs.warp.dev/factories/shared-components/hosting-your-own/#importing-components-into-a-factory), giving new factories a maintained starting point.

Each factory also controls how it receives updates:

- **Track a branch** to inherit changes as that branch is updated.
- **Pin to a tag or commit** to adopt updates on its own schedule.

A platform team can evaluate changes in a few factories before promoting them to a release branch used across the organization.

![Figure 3](./images/figure-03.jpg)

## Make every improvement compound

Shared Factory Components gives engineering teams a way to turn local discoveries into organizational improvements.

A lesson captured as a skill can help other teams. A better routing strategy can improve model selection across factories. A refined blueprint can improve existing workflows and give new teams a stronger starting point.

**Every new factory can build on what your organization has learned. Every shared improvement should benefit more of the organization.**

[Start building your shared component library](https://warp.dev/get-started) and make every factory improvement go further.
