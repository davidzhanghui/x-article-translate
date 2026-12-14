# The Proactive Agent Platform

- **Author:** Ashpreet Bedi (@ashpreetbedi)
- **Published:** 2026-12-12T17:05:22.000Z
- **Source:** https://x.com/ashpreetbedi/status/2131797572226351178

![Cover](./images/cover.png)

---

Agents are taking a jaw-dropping leap in utility, going from reactive (waiting for work) to proactive (identifying and executing work on their own).

I remember the first time I used Claude Code. Even though it was rough, it was clear that this would change software engineering forever. For those of us experimenting with proactive agents, the feeling is familiar.

At Agno, we have a long backlog of [GitHub issues](https://github.com/agno-agi/agno/issues). We ship faster than we can update our [documentation](https://docs.agno.com/). We'll answer the same question in Slack half a dozen times before someone gets around to writing a guide.

I'm pretty sure if I asked anyone at Agno if we should do a better job at these, the answer would be **resounding yes**. I'm also sure if I asked them what they were working on today, this work wouldn't even be close on the priority list.

**If everyone at Agno had the world's best personal agent, would we still be playing catch-up on these tasks?**

Whose agent would pick up the work that belongs to the company?

The fundamental purpose of a personal proactive agent is to increase the capacity of an individual. **How do we increase the capacity of the entire company?**

The Proactive Agent Platform

What if we gave the company its own proactive agent?

An agent that works on behalf of the company, taking on the long tail of work that:

1. Belongs to the company, not one particular person.
2. Needs to be done but is usually a grind.

If we want to build a company run by agents, this is the first step in that journey.

Today, I can have 10 coding agents working in parallel, but I'm still the orchestrator. I'm still the one figuring out what needs to be done, who should do it and whether it actually got done.

Take keeping our documentation up to date as an example.

I can ask a coding agent to go through our latest release, figure out what's changed and update our documentation. It does a pretty good job.

What I'd really like to say is:

> Keep our documentation and examples up to date with every release.

**And I'd like to say that once.**

Over the lifetime of Agno, this would involve thousands of changes to our documentation and examples, multiple agents working together and hundreds of releases. I'd like all of this to happen automatically, with our team getting involved when a decision needs our judgment.

Now imagine giving agents 10, 20 or even 100 such responsibilities across engineering, sales, marketing, support and operations.

What would it take to build a system that could do this?

**That's the proactive agent platform we're building at Agno.**

![Figure 1](./images/figure-01.jpg)
*Our agent platform at Agno.*

## It starts with a Goal

The defining primitive of this new paradigm is a **Goal**. For example: "Keep our documentation and examples up to date with every release".

Now, when I say goal, you might imagine an agent running in a loop trying to achieve that goal. What I have in mind is slightly different.

We give the entire agent platform a Goal and the system works towards it. Over the lifetime of a Goal, the platform might create hundreds of Projects and thousands of Tasks that get picked up and completed by agents, teams, workflows and people working together.

Goals are ongoing. We can finish updating our documentation for a particular release, but we're never really done keeping our documentation up to date.

At Agno, we have Goals like:

- Reduce the number of open issues in the Agno repo.
- Find and fix security vulnerabilities as they come up.
- Turn recurring support questions into help articles.
- Keep our documentation and examples up to date with every release.

Goals don't have to be lofty or particularly ambitious to be useful. They just need to define an area of work that agents can take over somewhat reliably. As models get better, we can get more ambitious with the Goals we give them.

Each Goal has a set of **Sources** that agents use to find work. For example, if our Goal is to reduce the number of open issues in the Agno repo, our Sources would be the GitHub repository and the `#bugs` and `#feedback` channels on Slack.

So now our agents know what we want to achieve and where to look for work.

When should they look for work? And what should they do when they find something?

## Routines & Subscriptions

There are two ways I'd like our agents to find work.

The first is to go looking for it periodically. We call these **Routines**.

For example, every morning at 9am, a Routine goes through our GitHub issues, reads the conversations in `#bugs` and `#feedback`, checks what we're already working on and proposes which issues we should pick up next.

We've asked it to focus on the highest ROI items. Issues that affect multiple users, fixes that are close to completion and easy wins that have been sitting in our backlog for months.

We've also asked it to only focus on two issues at a time. I'd much rather have our agents finish two things every day than start twenty.

At 4pm, another Routine follows up on the issues we're working on. Has someone opened a PR? Is a contributor waiting on us for a review? Can we verify a fix and close the issue?

A Routine is simply a cron job that runs an agent on a schedule, with access to a Goal, its Sources and instructions on what to do.

The second is to give our agents the ability to subscribe to events as they happen. We call these **Subscriptions**.

For example, if we publish a new release of Agno, I'd like our documentation agent to get to work right away. If a customer reports a bug in Slack, I'd like an agent to start investigating it while the customer is still around to answer questions.

A single Goal can have multiple Routines and Subscriptions.

Now, what happens when an agent finds something interesting?

## Findings & Tasks

Let's say one of our Goals is to help get customer pilots moving.

An agent reading through our sales conversations notices that a customer is waiting on production credentials to start testing. A few days later, someone in Engineering mentions that the demo environment is live.

How many people read both conversations?

I'd love for our agent to put two and two together and tell us:

> **The pilot may be able to start testing this week** 
> Sales mentioned that the customer is waiting on production credentials. Engineering just confirmed that the demo environment is live. The customer may be able to start testing there while they wait for credentials.

We call this a **Finding**. Something an agent discovered while working towards a Goal that it thinks is worth bringing to our attention.

Sometimes my response to a Finding might simply be "Thanks, good to know."

Other times, I might say "Can you check with Sales and get back to me?"

Now we have a **Task**.

But the best part of a proactive agent platform is that agents can propose Tasks on their own.

For example, if an agent finds three customers reporting the same bug in Slack, it can propose a Task to reproduce the bug, fix it and open a PR. All I have to do is approve it.

A Task is an individual unit of work that can be assigned to an agent, a team of agents or a workflow.

![Figure 2](./images/figure-02.jpg)
*CompanyOS Inbox, with a proposed Task waiting for approval and updates from coding agents.*

Now imagine we have 50 Goals, hundreds of Routines and Subscriptions, and thousands of Tasks being worked on by agents across the company.

Who's keeping track of all of this? Who decides which Findings are worth sharing, which Tasks we should pick up and when to get a person involved?

**Am I still the orchestrator?**

Super Agent

If I'm still the orchestrator, I've just created a full-time job for myself :)

Enter Super Agent.

Super Agent is the company's **chief of agents** and the key that makes your agent platform proactive. It does three things:

1. It decides what needs our attention. It keeps track of everything happening across the platform and reaches out when there's something worth knowing or a decision to be made.
2. It manages our agents. It picks the right agent, team or workflow for a Task, gives it the context it needs and follows up until the work is done.
3. It manages our platform. We can ask it to set a Goal, create a Routine or even build a new agent or workflow for a particular kind of work.

At Agno, every 15 minutes, Super Agent checks what's happening across our platform and asks a fairly simple question.

**Is there anything that needs the team's attention?**

If there is, it reaches out to us in Slack. Otherwise, it stays quiet.

Here's an example of a conversation I'd like to have with Super Agent.

> **Super Agent** 
> 
> I found 3 GitHub issues and 2 conversations in `#bugs` about having to `@mention` an agent on every reply in a Slack thread. Even when the agent asks you a question, you have to tag it again to answer. 
> 
> Should I have Claude Code add a way to continue the conversation after the first `@mention`?

I reply:

> `@Super` go ahead

Super Agent creates a Task, assigns it to Claude Code and gives it the context it needs to get started.

A little while later, I hear back in the same thread.

> **Super Agent**
> 
> Claude Code has added a reply_to_thread_after_mention setting. 
> 
> Once you mention the agent, you can keep talking to it in that thread without tagging it again.
> 
> Should we enable this by default or make it opt-in. I'd keep it opt-in so existing Slack apps keep behaving the way their teams expect.

I reply:

> `@Super` let's make it opt-in. Also make sure the agent stays quiet when people in the thread are talking to each other.

A little while later:

> **Super Agent**
> 
> The PR is ready for review. We've made thread follow-ups opt-in and tested that the agent responds to questions and corrections while staying quiet during conversations between other people. 
> 
> I've also updated the documentation and added an example.

Normally, I'd either run into this issue myself or spot it on GitHub. Then I'd have to connect it to what users were saying in Slack, figure out what we should do about it and write a prompt for a coding agent. I'd have to keep track of its progress, review its work and ask for changes.

In this example, I didn't do any of that.

**I made a product decision.**

The best part is that someone else at Agno could have made the same decision too. Super Agent works on behalf of the entire company.

What does it take to run a company with agents?

I spend a lot of time thinking about what Agno would look like if we were to run it with agents.

What if our documentation was always up to date? What if every GitHub issue was investigated, every PR was reviewed and every user who reported a bug heard back when it was fixed?

How much more could we accomplish as a company with the same number of people?

At Agno, we're building what we believe are three foundational pieces of a company run by agents.

1. **CompanyOS** gives agents a way to understand what the company wants to achieve, organize the work and keep track of what's been done.
2. **Super Agent** orchestrates the agents, teams, workflows and people working towards those Goals.
3. **Proactivity** gives agents the ability to identify work on their own, take it on and bring us in when they need our judgment.

Put these three together and you have a proactive agent platform for your company.

The part that I'm looking forward to is that as our agents get better, can we give them increasingly ambitious Goals? We might start by asking them to keep our documentation up to date but can we eventually give them responsibility for the entire developer experience?

What would that look like for your engineering team? Your sales team? Your customer support team?

How far can we take this? I don't know but we're going to find out by running as much of Agno as we can with agents.

And we'd love for you to do the same.

**What's something everyone at your company agrees is worth doing but somehow nobody ever gets to?**

[Set up your own proactive agent platform](https://docs.agno.com/agent-platform/setup) and make that your first Goal.
