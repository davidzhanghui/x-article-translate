# Dawn of the Super Agent

- **Author:** Ashpreet Bedi (@ashpreetbedi)
- **Published:** 2026-11-16T00:21:22.000Z
- **Source:** https://x.com/ashpreetbedi/status/2122122822310908372

![Cover](./images/cover.png)

---

"Can an agent manage a technical product by coordinating coding agents?"

A few months ago if you'd asked me if an agent could run Agno, I would have said NO. Impossible. Too many moving parts. The system was too complex, I hated the writing style, and we had to be involved in the design decisions.

But around september, we noticed a step change improvement in how coding agents made decisions. They went off on fewer tangents, made better design decisions and were more thorough in their work. Astra's even half-decent at writing docs.

I started trusting them with more ambitious work. Now I use one super-session to coordinate everything.

I still run my agents manually, pass context between them, check for reviews and take things to the finish line. But that one long-running super-session is my partner in crime.

Now the question is: can I hand over this coordination to a super-agent? Can a super-agent eventually run Agno for me? I'm at the beginning of this journey so if your team is spending more and more time managing agents, follow along.

## What is a Super Agent?

A Super Agent sits on top of your coding agents and coordinates their work. You give it an outcome, it figures out what to do, which agents to use and how to get it done.

Today I do all of this manually. It makes sense to take this step by step, so here's what I'd consider a success for Super Agent v1:

**1.** **Given a PR, run my review-fix loop.**

This is a big time sink that super can take over. I do most of my development using coding agents. Claude or codex will write the spec, I'll review the design, they'll implement it and run tests. Once the PR is up, I ask claude and codex for reviews, take their findings back to the original agent and ask it to fix what's valid and relevant. No nitpicking. Then we review again and repeat a few times. I want to hand over the whole coding-agent orchestration to super and get back a PR that's ready for merge.

**2. Investigate an issue, propose a fix.**

As of today Agno has 950 open issues. Whenever a new issue opens, I want super to kick off codex, reproduce it, figure out what's going on. If it's a bug, write a failing test, work on a fix. If it's a question or an issue that's been fixed, answer it and close the issue. If it's a new feature worth considering, propose a Project (see #5).

**3. Keep cookbooks and tests up to date.**

Agno has a lot of moving parts and we test the framework using cookbooks and tests. Super can keep the cookbooks up to date as the framework changes. Today I coordinate a lot of this manually. I want super to do it without me asking.

**4. Keep the docs current.**

When the code changes, figure out which docs need to change with it. Update code examples, update explanations and flag anything that needs us.

**5. Build new features.**

I'm confident most large features will be human driven, I'm sure super can pick up small features: add a model provider, add a toolkit, things that follow an existing pattern and don't have a large blast radius. Super can propose a project for a feature, break it down into Tasks, assign them to the right agents and follow them through implementation, testing and review. My hope is that by mid to late 2027, it can carry substantial feature development on its own, bringing me in only for the big decisions.

This is the first milestone because I know the work. I do it myself, and I know how much of my time goes into coordinating agents. I want to hand that coordination over.

## What Super Agent looks like

Super-agent coordinates coding agents to deliver outcomes. A big part of this is figuring out the scope of the work and choosing how to get it done:

1. It can run a coding agent and handle the back and forth.
2. It can create workflows for repeated operations (like my review-fix loop) and run those workflows as needed.
3. It can create projects for large outcomes, breaking the work into smaller tasks and seeing them through.

For example, fix an issue, super might start with Claude Code. Get a PR ready for review, super will run the review-fix workflow. For a larger feature, super will create a Project with Tasks and see it to completion. When an agent finishes, super needs to read what came back and decide whether to continue or bring me in.

We have many of the pieces in place, but I haven't yet connected them in a way that I can hand over my work and trust it to deliver. I'll keep sharing what works and what breaks.

More soon,
Ashpreet
