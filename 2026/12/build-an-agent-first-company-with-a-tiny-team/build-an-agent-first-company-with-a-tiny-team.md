# Build an Agent-First Company With a Tiny Team

- **Author:** The Startup Ideas Podcast (SIP) 🧃 (@startupideaspod)
- **Published:** 2026-12-09T20:58:39.000Z
- **Source:** https://x.com/startupideaspod/status/2130769114465714573

---
*How a three-person team runs nine AI agent departments*

Learn how Kenshi Arasaki grew his app from zero to an $80 million run rate in seven months. See his nine agent departments, how each one earns autonomy, how their memory works, what it all costs, and how three people match the ad output of a top mobile game studio.

The Startup Ideas Podcast, with Kenshi Arasaki

## Three People, Nine Agent Departments

The setup behind the fastest-growing company Kenshi has worked on.

Kenshi Arasaki and two co-founders run the whole company. Every morning they hold a daily sync, brainstorm what they want, and hand the work to their agents.

His app went from zero to an $80 million run rate in seven months. Kenshi says the team spent the whole summer refreshing its revenue dashboards in disbelief.

![Figure 1](./images/figure-01.jpg)

In Kenshi's view, a huge gap sits between what a small team can build with AI today and how people use it.

This guide breaks down his factory:

- The nine departments and how you talk to them
- How each department earns autonomy
- The memory that makes them compound
- The agent that builds new agents
- What it costs per day
- Where to point it, and how to run distribution

## Set Up Your Departments

Give each job its own agent department, run in the cloud and managed through Slack.

All nine departments run on cloud servers. The founders talk to them through Slack, the same way they'd message a human coworker.

![Figure 2](./images/figure-02.jpg)

The factory today:

- New Agent: Builds new departments
- Customer Support: Runs fully on its own
- Product Performance: Analyzes product metrics
- Creative Ops: Makes and tests ad creatives, about 3,000 a month
- Chat QA: Checks product quality
- Marketing Ops: Runs marketing campaigns
- UGC Ops: Runs UGC campaigns and manages the influencers
- SEO Ops: Writes SEO content and handles App Store optimization
- LLM Ops: Watches every LLM provider for quality, cost, and P50 and P90 latency

A day's work moves like this:

Daily sync → brainstorm → Slack message → agent department → finished work

## Let Each Department Earn Autonomy

Start behind human gates, then remove gates as trust grows.

Every department starts out semi-manual, with tons of human gates. Kenshi calls the first outcomes terrible, bad enough that he wondered why they started.

Creative Ops shows the path. At first, Kenshi reviewed every step:

Idea → ad script → generated assets → final ad → launch

![Figure 3](./images/figure-03.jpg)

Today the department runs on its own up to one call, the go or no-go on launch. Customer support and product performance run fully on their own.

Greg plots this on two axes, trust and autonomy. Each department lands at a different point, and founders act as creative directors for their agent departments.

Two gates stay in place for now. Humans approve anything published outside the company and anything that spends money. Kenshi may raise the budget departments can spend on their own later.

The speed of that trust comes from your feedback. Kenshi explains the higher-level principles behind good outcomes, the way you'd manage a real employee.

**"Tell it why it's wrong."**

![Figure 4](./images/figure-04.jpg)

The curve he sees:

- First runs: Terrible output
- Around iteration 6: Passable work
- Around iteration 20: Better than you on narrow tasks

Customer support proves it. At his previous company, Kenshi ran a team of 15 to 20 support agents and prided himself on great support. His agent support department now beats that team, fully on its own.

## Give Every Department a Memory

Each department gets the same five parts, and memory makes them compound.

Kenshi gives every department a set of primitives:

- Skills
- Memory
- A self-improvement loop
- A configurable model (the team uses Gemini Neon or Argon for writing, in place of Claude)
- Scheduled jobs for repeatable tasks and loops

Memory lives in thousands of markdown files, stored in Git. Each file fits one of three types:

- Facts: What must load on every run
- Logbook: What the department already did, so it knows the history and state of things
- Lessons and rules: Past mistakes, the feedback, and what it learned

A small local embedding model indexes those files into a Postgres database. Before every task, the agent asks "what do I know about this," then loads only the relevant subset. That keeps the context small.

![Figure 5](./images/figure-05.jpg)

Task → "what do I know about this?" → search Postgres → load facts, logbook, lessons → do the work

Greg calls this one of the biggest takeaways of the episode. In his experience, non-technical builders tend to skip memory, and a department needs it to get better over time and stay accurate.

Kenshi's version is short:

**"If you just give your agent some way to improve itself with feedback, eventually... you'll just get there."**

## Let an Agent Build Your Agents

A New Agent department interviews you and writes the spec.

Kenshi often starts with a fuzzy picture of what he wants. So every new department starts with an interview, a loop inspired by Claude Code.

![Figure 6](./images/figure-06.jpg)

The flow:

Describe the job in the New Agent channel → interview → extend an old department or spawn a new one → spec → new Slack channel → you get invited

The spec covers nine categories:

- Identity and mission
- Responsibilities and concrete tasks
- Data sources
- Tools and dependencies
- How to make decisions
- Guardrails (straight to customers, or a draft first)
- Scope of tasks in Slack
- Scheduled loops
- Success metrics and self-improvement

The interview keeps overlap between departments as small as possible.

Each department has its own brain, and all of it sits in the cloud. Together they form one giant company brain. The marketing creative department talks to customer support and Creative Ops all the time to make better campaigns.

Sometimes departments argue, because they read different sources of information. The founders step in and name the one authoritative source for all of them.

## Build the Factory in Half a Day

Describe the structure to a coding agent and point it at good repos.

Kenshi admits the build is lightweight. You need vertical agents, memory, a self-improvement loop, and a chat interface with threads. His team picked Slack because they like messaging and wanted to talk to agents like coworkers.

Describe that structure to Claude, Codex, or Antigravity. Then point it at repos you like for inspiration.

![Figure 7](./images/figure-07.jpg)

For memory, the team used G-Brain by Garry Tan. Their agents already wrote piles of markdown, and the core problem was recall across all those files. Kenshi gave Claude the repo link and asked what to take from it, based on his requirements.

Models tend to scope creep and overcomplicate things. So Kenshi asked some version of "how do you make it simpler and better?" about 20 times over.

Kenshi and his co-founders have computer science backgrounds, and that helped on design decisions. He still believes a product manager or marketer could point an agent at this episode plus a good memory repo and get a solid version running.

Expect a working setup in about half a day.

As models improve, Kenshi strips away more of the memory frameworks, because something simple works. The job shifts toward organizational design: how you work with agents, and how each one gets the right information for its task.

## Match Agent Spend to Revenue

Nine departments cost about $1,700 a day in model fees.

The fleet runs on a mix of frontier models: GPT Astra, Neon, Argon, Opus 5.5, and Fable.

![Figure 8](./images/figure-08.jpg)

The math, by Kenshi's estimate:

- Cost: About $1,700 a day
- Same money in salaries: About three fully loaded entry-level employees (health care, time off, and the rest)
- Output: The work of almost 60 full-time employees

At a $70 to $80 million run rate, the team needs the API. Early on, an Ultra subscription can get you by.

Greg would hold off on $1,700 a day while revenue sits at $17 a day. A new company starts with far fewer ads and support requests, and agent costs scale as requests come in.

## Point the Factory at Your Edge

AI amplifies your taste, judgment, and domain expertise.

Kenshi sees AI as great at micro-optimization, execution, and hill climbing. It still needs a source of creative entropy, and that comes from you.

**"These tools are just an amplifier for you."**

![Figure 9](./images/figure-09.jpg)

His own edge took 13 years to build. His previous company made mobile games, and its best game had a 70% female audience. He has built games for women for over 13 years.

Kenshi sees games for women as probably the largest underserved consumer market out there. Skeptics look at products like his and assume AI porn. The first generation of these apps were explicitly NSFW, and they all got taken down from the App Store. A new generation builds narrative games for women that are completely safe for work.

Narrative games play like choose your own adventure. Hits like Episodes, Choices, and Love and Deepspace pair you with a character, like a European heir banished from his family for falling in love with a commoner. You pick from three choices about what to do next.

Top games in the category keep teams of 300 to 1,000 writers working full time.

AI changed the format. Branching storylines became free-form, back-and-forth chat with infinite content.

Kenshi's app works like Tinder. You swipe to chat with fictional characters, and as you chat, they reveal secrets, lore, and their storyline. The feel is fanfic and Wattpad.

The audience is women 24 and up. The number one customer profile is the caretaker, a mom in her early thirties who has put the kids to bed. With half an hour free, she chats with her characters in place of Netflix.

For proof, Kenshi points to Sensor Tower. Its last-30-day worldwide net revenue (after Apple's 30% cut) lines up with about a $70 million gross run rate.

Greg pulls two filters from the story:

- Underserved audience: Pick one you understand intimately. Greg's example is older adults, who feel young and want products built for them, minus the gray-hair positioning.
- New AI capability: Ask what AI made possible in the last 12 months. Kenshi's app at today's quality was out of reach five years ago.

Kenshi jokes that "make me $1 million make no mistakes" stays out of reach, at least for now. You still need a strong, opinionated belief about where you can win. Find what you're really good at that sets you apart from other founders, "and just throw it at that."

## Run Distribution at Studio Scale

Use agents to match the ad volume of a top-grossing studio.

Kenshi came from mobile games, one of the bloodiest red oceans for distribution. So the team runs performance UA and judges every ad by return on ad spend (ROAS). A large share of the departments work on distribution.

The product was new for its audience, so ROAS came in strong. The team cranked up ad spend.

![Figure 10](./images/figure-10.jpg)

The scale math:

- Top-grossing studio: 3,000 to 5,000 video ad creatives a month, made by whole buildings of people
- Kenshi's team: About 3,000 creatives a month, with three people

The models know enough about distribution to set up the structure and manage campaigns. You still supply the creative insight on which ads speak to your audience.

Kenshi's starter playbook, the advice he'd give a friend over coffee:

Meta Ad Library → ads from your niche, top competitors, and similar categories → your agent explains why they work → new ads → judge panel rates them → test → feedback → better ads

Build that panel of judges to model the mind of your core customer. Expect the first versions to suck. Test them, give feedback, and they get better.

Greg adds two moves for anyone newer to marketing:

- Feed your agent marketing podcasts, books from top mobile game and e-com marketers, and David Ogilvy's fundamentals.
- Build a loop that finds ads in your niche or others, makes new ones in a similar style, and rates each one with an eval. Greg calls this productizing the CMO.

## Action Checklist

![Figure 11](./images/figure-11.jpg)

- Split your work into agent departments, each with its own Slack channel
- Start every department behind human gates
- Give feedback that explains why, then remove gates as trust grows
- Store memory as facts, a logbook, and lessons, and search it before every task
- Use an interview agent to write the spec for each new department
- Describe the structure to a coding agent and keep asking for simpler and better
- Match agent spend to revenue
- Point the factory at an underserved audience you know well
- Start distribution with the Meta Ad Library and a customer judge panel

## Final Thoughts

Kenshi hopes people see how simple this can all be. Point a coding agent at the structure and add the self-improvement loop.

"It'll amplify whatever you do."

Kenshi Arasaki, co-founder
