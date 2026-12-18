# How to Build a Software Factory with GPT-6.3 Astra and agent37 overnight ( Full-course )

- **Author:** Movez (@0xMovez)
- **Published:** 2026-12-17T14:13:31.000Z
- **Source:** https://x.com/0xMovez/status/2133566261262995619

![Cover](./images/cover.jpg)

---
**GPT-6.3 Astra is the first model you can honestly leave alone for a night, and 99% of people still babysit it in a chat window until 2 AM**

- half of them type one prompt, watch it for twenty minutes and close the laptop, which kills the run
- the other half turn on Persistent mode with "make my app better" and wake up to a diff nobody asked for

OpenAI shipped the model on December 11:

![方形资料图片](./images/figure-01.jpg)
*OpenAI
@OpenAI
·
12月12日
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
显示更多
3,777
1.6万
9.2万*

> **Before the alpha, follow my Substack for more:** [**substack.com/@0xmovez**](https://substack.com/@0xmovez)

If you think a software factory is a Fortune 500 thing with a platform team and a Kubernetes bill, you're not alone. I thought the same.

But a software factory is just three boring things: a queue of well-written tickets, a computer that stays on after you close the laptop, and gates that say no without you.

The model part got solved this week. Claire Vo let GPT-6.3 Astra and Codex Persistent mode run for 12 hours and ripped 250,000 lines of code out of her repos.

OpenAI's own team shipped about 1 million lines and 1,500 merged pull requests with zero hand-written code, using Codex runs that sometimes worked on one task for over six hours.

What still breaks is everything around the model.

Armin Ronacher ran an Astra factory for 35 hours on a single prompt: 79 commits, around $1,200 of API, and in his words nothing of value. Same model. No queue, no gates, no stop rule.

In this article, I'll show you exactly how to build the version that works:

- which work belongs on a night shift, and which work burns money in the dark
- a factory floor on [Agent37](https://www.agent37.com/solutions/codex-hosting): one foreman, a warm worker template, a fresh sandbox per ticket
- the ticket format Astra finishes instead of wandering off with
- Persistent mode for the foreman, plus a cron that starts the shift without you
- best-of-3 for hard tickets, so you pick from three working attempts in the morning
- gates in code that stop the 35-hour disaster before it starts
- 8 prompts from the OpenAI team on Astra, AGENTS.md and agent teams
- a 07:30 report on your phone, 12 copy-paste factory prompts, and the real bill for one night

One evening of setup. So bookmark this, you'll come back to it.

How the factory works

One model, three jobs, one dumb script in the middle that never thinks, only counts.

![Figure 2](./images/figure-02.jpg)

- GPT-6.3 Astra, Persistent mode - the foreman: reads the queue, writes briefs, decides what runs three ways, writes the morning report.
- GPT-6.3 Astra, medium - the workers: one ticket each, one sandbox each, loop until their own tests pass.
- GPT-6.3 Astra, low - the reviewer: a fresh session that never saw the worker's reasoning and tries to break the diff.
- night.js - plain code: caps, tests through exec, diff budgets, the ledger, the stop time.
- [Agent37](https://www.agent37.com/docs/agents-api/codex.md) - the floor: Codex on always-on instances, crons that wake sleeping boxes, forks for best-of-3.

Why one model for every seat? Because Astra finally holds up in all of them. Shinsuke Kagawa replaced his cheap-model routing with Astra everywhere, medium for design and low for routine work and review.

Theo put orchestration on his list of things it's world class at:

![Figure 3](./images/figure-03.jpg)
*Theo - t3.gg
@theo
·
12月12日
GPT-6.3 Astra is world class at:
- Coherence
- Design
- 3d
- Architecture
- Game dev
- Orchestration
- Being nice to work with

Idk how they made such an insane jump in so little time but I promise y'all. They did it.

Only reason to use Neon now is extreme performance
显示更多
引用
Theo - t3.gg
@theo
·
12月12日
GPT-6.3 Astra is the best model ever made. It fixed my complaints and also broke my brain.
161
197
4,398*

You can still put Opus 5.5 or Gemini 4 Neon in the reviewer seat for a second opinion. But start with one model. Fewer moving parts at 3 AM.

**01. Pick the right work for the night**

The factory is only as good as the tickets you feed it. Night work has one rule: the scope is clear, the job is long, and a machine can check the result.

OpenAI says it plainly in their launch thread: use Persistent mode to migrate a large codebase, simulate thousands of ways people use your app, or take on projects you'd normally stay up all night prompting.

![Figure 4](./images/figure-04.jpg)

> **Good night tickets:**

- migrations with a test suite: JS to strict TypeScript, ORM upgrades, framework majors
- deleting dead code and vendors behind a passing suite (Claire's 250K lines, her $16K of SaaS replaced in about 6 hours)
- test backfill for one module, with a coverage number to hit
- a bug queue where every bug has a reproduction
- doc gardening and small refactors against written rules, the "garbage collection" agents OpenAI runs in the background

> **Bad night tickets:**

- "improve the onboarding": no finish line, so the model invents one
- anything that needs a product decision halfway through
- anything touching production data, payments or secrets

Claire Vo's run is what a good night ticket looks like: one clear job, a suite to check it, 12 hours.

![Figure 5](./images/figure-05.jpg)
*claire vo 🖤
@clairevo
·
12月12日
回复 
@clairevo
YES of course I also did *real* engineering, including ripping 250,000 lines of code out of my repos by letting gpt-6.3 + codex persistent mode run for 12 hours
4
79*

Armin's run is the cautionary tale here. One open goal for 35 hours, and the model kept going because nothing told it to stop.

Task names drifted into strings like "8b2c2b2b checkpoint1". It didn't fail because Astra is weak. It failed because the job had no edges.

![Figure 6](./images/figure-06.jpg)

> **Your time window:**

- 22:30 shift starts, from a cron, not from your laptop
- 06:30 no new work is dispatched, running tickets finish or park
- 07:00 the report is written
- 07:30 it's on your phone

Builders already work this way. In Theo's own published T3 Code telemetry, his requests peak between midnight and 4 AM Pacific, and 97.5% of 6,786 delegated agent tasks completed.

The night is when the agents do the work.

**02. Set up the factory on Agent37**

A night shift needs a computer that doesn't sleep when you do. Your laptop is the wrong place: close the lid and the run dies with it.

[Agent37](https://www.agent37.com/solutions/codex-hosting) runs Codex on its own always-on instance, signed in to your own OpenAI account. Each instance has its own disk, its own URL and a terminal in the browser, and it bills by the minute.

![Figure 7](./images/figure-07.jpg)

![Figure 8](./images/figure-08.png)

> **Box 1 · the foreman:**

One agent37-codex instance that lives for weeks. It holds the queue, the ledger and the dispatcher script.

```python
# the foreman: Codex on your own OpenAI key
curl -X POST https://api.agent37.com/v1/instances \
  -H "Authorization: Bearer $AGENT37_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "template": "agent37-codex", "name": "foreman",
        "env": { "OPENAI_API_KEY": "sk-...", "AGENT37_API_KEY": "sk_live_...",
                 "GH_TOKEN": "ghp_..." } }'
```

Two ways to pay for the model. Pass OPENAI_API_KEY and every token bills to the API.

Or open the terminal on port 7681 and run codex login --device-auth to use your ChatGPT plan, which now gives 3x the Astra usage of 6.2 on Plus, Pro and Business.

Pick one per instance: a device login logs out the API key.

> **Box 2 · the worker template:**

Workers should start warm: repo cloned, dependencies installed, test suite already run once. Agent37 can't snapshot its own agent templates, so you build a small image of your own on top of the Codex base:

```python
# Dockerfile.worker
FROM ghcr.io/agent37-platform/codex-base:latest
RUN git clone https://github.com/you/app /workspace/app \
 && cd /workspace/app && npm ci && npm test -- --passWithNoTests || true
COPY AGENTS.md /workspace/app/AGENTS.md
```

Register it as a workspace template, boot one instance, let it finish the first install, then snapshot that instance. Every worker you create tonight starts with everything already on disk:

```python
# snapshot a warmed-up worker into a template
curl -X POST https://api.agent37.com/v1/instances/$WARM_ID/snapshot \
  -H "Authorization: Bearer $AGENT37_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "name": "night-worker", "description": "app cloned, deps installed, tests green" }'
```

![Figure 9](./images/figure-09.jpg)

Snapshot again under the same name whenever main moves a lot. The template gets a new revision, and old ones stay pinnable as night-worker@3.

> **Limit the network:**

Every standard instance runs under gVisor with its own filesystem, and you can cut its internet down to a list. Workers need GitHub, OpenAI and Agent37's own API. Nothing else.

![Figure 10](./images/figure-10.jpg)

```python
# every worker: GitHub, its model API and Agent37, nothing else
curl -X PATCH https://api.agent37.com/v1/instances/$WORKER \
  -H "Authorization: Bearer $AGENT37_API_KEY" -H "Content-Type: application/json" \
  -d '{ "network": { "allow": ["github.com", "api.openai.com", "api.agent37.com"] } }'
```

Allow-lists cover HTTPS on port 443, up to 100 entries. Keep [api.agent37.com](https://api.agent37.com/) in the list, or the worker can't report back.

Put production keys nowhere on this floor. A worker that can't reach prod can't break prod at 3 AM.

**03. Write the tickets and AGENTS.md**

Astra works best when a goal has three parts. OpenAI's own Persistent mode guide uses the same shape: outcome, constraints, verification.

So every ticket in night/queue.md gets four fields, and the dispatcher refuses tickets that miss one.

```python
## T-14 · Migrate billing/ to strict TypeScript
outcome:      every file in src/billing is .ts, "strict": true passes
constraints:  no `any`, no `@ts-ignore`, don't touch src/api or migrations/
verify:       npm run typecheck && npm test -- billing
budget:       90 min · 1 attempt · diff ≤ 1,500 lines
mode:         single            # or best-of-3 for hard tickets
```

![Figure 11](./images/figure-11.jpg)

> **Why the four fields matter:**

- outcome tells the worker what finished looks like, so it doesn't invent its own finish line
- constraints are the fence: files it must not touch, patterns it must not use
- verify is a command, not an opinion. Code runs it, not the model
- budget is time, attempts and diff size. That's what stops a 35-hour run

> **AGENTS.md is a map, not a manual:**

OpenAI's harness team keeps their AGENTS.md at about 100 lines, pointing into a docs/ folder that's the real system of record.

Their line: give Codex a map, not a 1,000-page instruction manual.

```python
# AGENTS.md (night-shift section)
- Run `npm run verify` before you say done. It must exit 0.
- One ticket = one branch = one PR. Branch name: night/T-<id>.
- Never edit files listed under constraints. Ask in NOTES.md instead.
- If you're stuck for 20 minutes, write what you tried to NOTES.md and stop.
- Architecture: docs/architecture.md · Conventions: docs/style.md
```

That "stop and write notes" line matters more than it looks. A worker that parks a ticket with good notes is a win. A worker that hacks around a test at 4 AM is a revert.

Write five tickets for your first night, not twenty. You'll learn more from reading five PRs carefully.

**04. Start the foreman with Persistent mode**

Persistent mode is what makes GPT-6.3 Astra a foreman instead of a chatbot. It keeps working on one request for hours, even over a day, and the time spent waiting between checks uses no model tokens.

![方形资料图片](./images/figure-12.jpg)
*OpenAI Developers
@OpenAIDevs
·
12月12日
回复 
@OpenAIDevs
With the new persistent mode in Codex and the API, set a deadline or let GPT-6.3 Astra work uninterrupted until the task is done.

Use it to migrate a large codebase, simulate thousands of ways people might use your app, or take on projects that you’d normally stay up all night
显示更多
51
74
748*

> **Option A · Persistent mode in the foreman's terminal**

Open the foreman's terminal from Agent37 (a signed URL for port 7681), start Codex inside tmux, pick GPT-6.3 Astra and type /persistent. Then give it the shift as one goal.

![Figure 13](./images/figure-13.jpg)

Eric Provencher from OpenAI's Codex team put it simply on launch day: Persistent mode replaces goal mode, and with an open-ended task it can keep working indefinitely.

That's exactly why the ticket needs edges.

![Figure 14](./images/figure-14.jpg)
*eric provencher
@pvncher
·
12月12日
Give this a read before trying persistent mode with Astra 6.3! It's a new way to work that replaces goal mode, and with an open ended task it can keep working indefinitely!

Try it for your most ambitious or creative tasks!
Long-running work | ChatGPT Learn
来自 learn.chatgpt.com
36
104
1,104*

Close the browser tab and go to sleep. The session lives on the instance, not on your laptop. That's the whole point of the floor.

Reasoning effort stays fixed while Persistent mode is on, and a persistent run can use far more tokens than normal turns.

Give it to the foreman. Workers run at medium.

> **Option B · Start the shift with a cron:**

An Agent37 cron fires a message into the instance on a schedule, wakes it if it's asleep, and runs the turn in a fresh session.

So the shift starts at 22:30 every weeknight, whether you remembered or not.

```python
# 22:30 Mon–Fri, Kyiv time: start the night shift
curl -X POST https://api.agent37.com/v1/instances/$FOREMAN/crons \
  -H "Authorization: Bearer $AGENT37_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "name": "night shift", "agent": "codex",
        "schedule": "30 22 * * 1-5", "timezone": "Europe/Kyiv",
        "prompt": "Start the night shift. Read night/FOREMAN.md and follow it until 06:30." }'
```

![Figure 15](./images/figure-15.jpg)

A cron turn runs at the effort you set, not in Persistent mode. That's fine for routine nights: the foreman's job is to start workers and watch them, and night.js does the counting.

> **On Agent37 · the foreman can schedule itself:**

Every Agent37 agent image ships an agent37 cron CLI that uses the instance's own credential. Tell the foreman to add tomorrow's report and it does:

```python
agent37 cron add --schedule "0 7 * * 1-5" --timezone Europe/Kyiv \
  --prompt "Write the morning report from night/ledger.jsonl. Follow night/REPORT.md."
```

A missed window is skipped, never backfilled, and a stopped instance stays stopped. So "stop the factory" is one call, and the schedule can't undo it.

What a persistent run looks like when it goes right: Thomas Ricouard built a 1:1 Paris Métro simulation with live data, almost in one shot from a single persistent run.

![Figure 16](./images/figure-16.jpg)
*Thomas Ricouard
@Dimillian
·
12月12日
My favorite demo of the new GPT-6.3 Astra persistent mode is probably Paris Métro, an 1:1 simulation of the Paris Métro, with live data! You can be a passenger but also drive the train! This was built almost one shot with a persistent run. 

…
https://metro-paris-simulator.openai.chatgpt.site
68
188
1,466*

**05. Give every ticket its own sandbox**

One ticket, one sandbox, one branch. Workers never share a disk, so two tickets can't step on each other's node_modules or each other's half-written files.

The dispatcher is plain code on the foreman box. The model decides what to dispatch. Code does the dispatching.

```python
// night.js · dispatch one ticket
const A37 = "https://api.agent37.com/v1";
const H = { Authorization: `Bearer ${process.env.AGENT37_API_KEY}`, "Content-Type": "application/json" };

async function startWorker(t) {
  const box = await (await fetch(`${A37}/instances`, { method: "POST", headers: H,
    body: JSON.stringify({ template: "night-worker", name: `night ${t.id}`,
      env: { OPENAI_API_KEY: process.env.OPENAI_API_KEY, GH_TOKEN: process.env.GH_TOKEN },
      metadata: { ticket: t.id, night: today() } }) })).json();

  await waitHealthy(box.id);                       // GET /v1/health?agent=codex
  const res = await fetch(`https://${box.id}.agent37.app/v1/responses`, { method: "POST",
    headers: { "X-Agent37-Key": process.env.AGENT37_API_KEY, "Content-Type": "application/json" },
    body: JSON.stringify({ input: brief(t), model: "gpt-6.3-astra",
      reasoning_effort: "medium", stream: true }) });
  return { box: box.id, session: await firstSessionId(res) }; // read response.created, then close
}
```

The turn keeps running on the worker after the dispatcher closes the stream. Follow it with GET /v1/sessions/{id}: while active_response_id is set, the worker is busy.

When it turns null, its last message is the answer.

![Figure 17](./images/figure-17.jpg)

> **Set the limits in code:**

```python
const CAPS = {
  parallel: 6,              // workers at once
  ticketMinutes: 90,        // wall clock per attempt
  tries: 3,                 // test-fix loops before parking
  diffLines: 1500,          // net lines per PR
  reviewRounds: 2,          // reviewer FAIL → fix → FAIL → park
  stopAt: "06:30",          // no new dispatch after this
};
```

Davis7 runs hundreds of Astra instances at once and had to build a load balancer for his home machines.

You don't need hundreds. Six parallel workers on one night queue is plenty, and the floor handles the machines:

![Figure 18](./images/figure-18.jpg)
*Ben Davis
@davis7
·
12月12日
回复 
@davis7
A system that's been load balancing all of the machines on my home server so that I can actually get all of the 3D renders done while 100s of 6.3 instances are running 

7/7
16
10
535*

> **On Agent37 · watch a worker without waking anything:**

Every instance has a file browser on port 8080 and a terminal on 7681, each at its own URL.

A webhook can POST to your server every time an instance changes status, so the dispatcher hears about a crash instead of polling for it.

![Figure 19](./images/figure-19.jpg)

**06. Run hard tickets three ways**

Some tickets have more than one reasonable answer: a tricky migration, a perf fix, a schema change. For those, don't pick the approach at night. Run three, and pick in the morning.

Agent37's fork copies an instance's whole disk into a new instance with its own id, URL and budget. Fork the warm worker three times while it's idle, and each attempt starts from the same files.

```python
# three attempts from one warm worker
for n in 1 2 3; do
  curl -X POST https://api.agent37.com/v1/instances/$WORKER/fork \
    -H "Authorization: Bearer $AGENT37_API_KEY" \
    -H "Content-Type: application/json" \
    -d "{ \"name\": \"T-21 attempt $n\", \"auto_sleep\": true, \"idle_timeout_seconds\": 3600 }"
done
```

Then send each fork the same ticket with a different instruction. Attempt 1 takes the obvious route. Attempts 2 and 3 are told to avoid it. Same brief, three real alternatives.

![Figure 20](./images/figure-20.jpg)

> **When the ticket touches a database:**

A fork copies the disk, but DATABASE_URL still points at the same database. Agent37's guide pairs every fork with a Neon branch, an instant copy-on-write copy of the data, so three attempts can migrate three copies at once and your real data stays untouched.

Three forks plus three branches take about half a minute.

> **How the winner is picked:**

- verify must exit 0. A red attempt is out, however nice it looks
- smaller net diff wins ties. Earendil's SlopCodeBench found line growth is a cheap slop signal
- faster test runtime breaks the last tie
- the reviewer reads only the winner, so you pay for one review, not three

Don't let a model pick the winner on taste. In Earendil's tests, cited in the write-ups of Armin's run, an AI judge did about as well as a random number generator. Tests and diff size are boring, and boring is what you want at 4 AM.

Keep best-of-3 for one or two tickets a night. It triples that ticket's token bill.

**07. Check the work with code**

Every gate the model can talk its way past is a gate you don't have. So the factory never asks a worker "are the tests green?". It runs the tests itself.

> **On Agent37 · run verify from outside the worker:**

```python
# **07. Check the work with code**

Every gate the model can talk its way past is a gate you don't have. So the factory never asks a worker "are the tests green?". It runs the tests itself.

> **On Agent37 · run verify from outside the worker:**
>
```

The worker can say anything it wants in chat. exit_code is what counts.

![Figure 21](./images/figure-21.jpg)

> **The four gates:**

1. verify: the ticket's command, run by code through exec, must exit 0
2. diff budget: git diff --shortstat main must stay under the ticket's line budget, and no file under constraints may change
3. review: a fresh Astra session at low effort gets the ticket and the diff, never the worker's chat, and answers PASS or FAIL with file and line
4. stop rules: 90 minutes, 3 tries, 2 review rounds, or 06:30. Whatever comes first parks the ticket with notes

> **Why the reviewer runs on a fork:**

Fork the finished worker and start a new session on the fork. The reviewer sees the exact checkout and can run anything, but it never read the worker's reasoning, so it can't inherit the worker's blind spots. When it's done, delete the fork.

Kagawa found Astra at low effort and Opus 5.5 at medium caught the same document conflict once the review prompt asked what a reader would implement wrong.

That framing is in the reviewer prompt below.

> **The kill switch:**

```python
# one call stops a worker and keeps its files
curl -X POST https://api.agent37.com/v1/instances/$WORKER/stop \
  -H "Authorization: Bearer $AGENT37_API_KEY"
```

A stopped instance bills disk only, and crons skip it with instance_stopped. Put a STOP file check at the top of night.js too, so you can halt the factory from your phone by creating one file.

OpenAI's system card is honest about why this matters: in some evaluations 6.3 was more likely to keep going past warnings or act beyond what was asked.

Gates are how you keep a persistent model's energy pointed at the ticket.

**08. Read the morning report**

The night's output is a ledger: one line per event, written by code. The report is the only part the model writes, and it writes it from the ledger, not from memory.

```python
{"t":"23:14","ticket":"T-14","event":"verify","exit":0,"diff":"+612 −1,880"}
{"t":"23:20","ticket":"T-14","event":"review","verdict":"PASS"}
{"t":"23:21","ticket":"T-14","event":"pr","url":"github.com/you/app/pull/412"}
{"t":"02:47","ticket":"T-19","event":"parked","reason":"tries","notes":"NOTES.md"}
```

> **On Agent37 · the 07:00 cron writes it, your phone gets it:**

The morning cron fires a fresh Codex session that reads the ledger and posts a short report.

Connect Slack, Gmail or Notion to the foreman through Agent37's app integrations and the platform registers the Composio MCP server with Codex for you, in ~/.codex/config.toml.

![Figure 22](./images/figure-22.jpg)

Read it in this order: parked tickets first, because they hold the questions only you can answer. Then the PRs with the biggest diffs. Merge the small green ones last, they're the safe ones.

> **Then turn the boxes off:**

- workers: delete once their PR is open. Their work lives in git now
- forks: delete the two losers of every best-of-3
- foreman: turn on auto-sleep so it bills disk only until the 22:30 cron wakes it**Insert image: fig-morning.png**

That loop is the factory. You write tickets in the evening, you merge in the morning, and the floor in between costs almost nothing while it waits.

![Figure 23](./images/figure-23.jpg)

Agent37's own customers run this pattern at much bigger scale. Freebuff moved nearly all of its cloud coding sandboxes to Agent37 in a week, and Perflo runs an always-on agent per customer without a DevOps hire.

Before you write your own factory prompts, steal from the people who built the model. In the two days after launch, the OpenAI team shared how they actually prompt GPT-6.3 Astra. 

What to cut from AGENTS.md, which rules Codex itself runs on, how to give it time, and how to split one run into a team of agents.

Each one below has the source next to it. Where the prompt is a quote, it's word for word. Where I turned tips into a prompt, I say so.

> **1. Clean up your AGENTS.md for Astra**

Eric from OpenAI's applied team posted four tips on launch day. The first one is the one most people skip: your AGENTS.md is full of rules you wrote for older models, and Astra doesn't need them.

![Figure 24](./images/figure-24.jpg)
*eric
@ericlim
·
12月12日
A few tips for getting the most out of 6.3 Astra:

- Revisit your AGENTS.md and existing prompts. Remove unnecessary instructions accumulated from older models while keeping important architectural conventions and security boundaries.

- Focus on the desired outcome, relevant
显示更多
Using GPT-6.3 | OpenAI API
来自 developers.openai.com
27
58
744*

I turned his four tips into a prompt you can run once per repo:

```python
Read AGENTS.md and every prompt file in this repo (prompts/, .codex/, docs/agents/).
They were written for older models. Clean them up for GPT-6.3 Astra:

1. Remove instructions that only exist to babysit a model: step-by-step recipes,
   "think carefully", repeated warnings, rules that say the same thing twice.
2. Keep architecture conventions and security boundaries exactly as they are.
3. Rewrite each task section as: outcome, constraints, acceptance criteria.
   Leave the implementation to the agent.
4. Add one line: "Challenge my assumptions, investigate failures,
   and try another approach within scope before you stop."

Show me a diff with one reason per removed line. Don't commit.
```

> **2. Add the 3 rules from Codex's own system prompt**

OpenAI's GPT-6.3 Astra guide quotes three rules straight from the Codex system prompt.

They fix the three ways a long run dies: the agent caves when you push back, stops at the first blocker, or goes silent for an hour. Vox pulled them out into a post with 700+ bookmarks:

![Figure 25](./images/figure-25.jpg)
*Vox
@Voxyz_ai
·
12月12日
Highly recommend adding these 3 rules from OpenAI's own Codex system prompt to your AGENTS.md.

OpenAI just shared them in the new GPT-6.3 Astra guide, for agents that cave, stall, or go quiet mid-run.

On pushback:
"When the user challenges your work, evaluate the feedback on
显示更多
28
53
801*

Paste them into AGENTS.md word for word. Every worker and the foreman in your factory reads them:

```
## Working rules (from the Codex system prompt)

On pushback:
When the user challenges your work, evaluate the feedback on its merits.
If your reasoning still holds, defend it. If you're unsure, investigate further.
If you were wrong, acknowledge the specific mistake and correct it.

On blockers:
If your chosen approach creates an obstacle causing you to stop or pause work,
change your approach within the task scope and continue unless the user's
instructions, an applicable policy, or a genuine technical dependency
independently requires that condition.

On long runs:
During ongoing work, aim to send a brief commentary update roughly every
60 seconds. Send the update at a natural time after the step you are
working on. Then carry on with the task.
```

In a factory, the blocker rule is the one that pays. Without it, a worker hits a failing install at 1 AM and waits for you until 7.

> **3. Move the project to Astra in one command**

OpenAI ships a docs skill in Codex that does the migration for you: model ids, removed settings and prompt changes. This is the command from their guide:

```
$openai-docs migrate this project to gpt-6.3-astra
```

Run it on the foreman's repo before the first night. It also catches API settings that no longer exist on 6.3, like the old Pro reasoning mode and the ultrafast service tier.

> **4. Write a goal that Persistent mode can finish**

OpenAI's Persistent mode guide gives every goal three parts: outcome, constraints, verification. Their own example is a JavaScript to strict TypeScript migration. Here it is in that shape:

```python
/persistent
Outcome: every file in src/ is TypeScript and "strict": true is on.
Constraints: no `any`, no @ts-ignore. Don't change runtime behaviour
or public APIs.
Verification: `npm run typecheck` exits 0 and the full test suite passes.
```

This is the same shape as the tickets in step 03. If a goal has no verification line, Persistent mode has no finish line.

> **5. Tell it how much time it has**

Tibo from OpenAI's Codex team posted the simplest prompt trick of the launch, and it got 2 million views. Astra listens to time:

![Figure 26](./images/figure-26.jpg)
*Tibo
@thsottiaux
·
12月12日
GPT-6.3 Astra answers well to time-based constraints. 

Try telling it "Quick, I need this in 2 mins" or "You can take 20 mins on this, no problem it's not urgent and I prefer it to be very polished".
1,363
1,365
2.4万*

```python
Quick, I need this in 2 mins.

You can take 20 mins on this, no problem it's not urgent
and I prefer it to be very polished.
```

In the factory this becomes the budget field on every ticket. "Budget: 90 min" isn't only a limit for night.js. It tells the worker how deep to go.

> **6. One prompt, six hours, a renderer from scratch**

Dominik Kundel works on Codex developer experience at OpenAI.

He gave Astra one prompt in Persistent mode with a 6-hour budget, and it built a GPU renderer from scratch to make the clip. This is his full prompt:

![Figure 27](./images/figure-27.jpg)
*dominik kundel
@dkundel
·
12月12日
This was a single prompt with GPT-6.3 Astra on Persistent and a 6h budget. The entire renderer is built from scratch.

👇 Full prompt 👇

Can you render a 40 second clip of driving through a sparse forest it was shot from the inside of a car from the POV of the driver. The sun is
显示更多
68
157
1,454*

```python
Can you render a 40 second clip of driving through a sparse forest it was
shot from the inside of a car from the POV of the driver. The sun is low at
sunset from the left side. The scene should be photorealistic and cinematic
with proper reflects and light artifacts created by the anamorphic lens.
Make the scenery as awe inspiring as possible. Create your own custom
renderer in C++ or Rust to render on GPUs. Work on this for 6h to get the
best possible result you can achieve.
```

Look at the last line. The outcome is a picture, but the time budget is explicit: "Work on this for 6h". That one line is what keeps a persistent run from stopping at the first good-enough frame.

> **7. Batch your feedback before bed and let subagents split it**

This is the closest thing to a software factory the OpenAI team has written up. Dominik made Astra's launch video in one Codex thread, mostly in Persistent mode, and wrote down how he ran it:

![Figure 28](./images/figure-28.jpg)
*dominik kundel
@dkundel
·
12月12日
 文章
What it’s like to direct a launch video with GPT-6.3 Astra
Earlier this year I started exploring making little animations in Codex. I saw with every model a minor improvement. But the first few visuals I got out of GPT-6.3 Astra were magical. So I figured,...
38
259
1,357*

His night routine: send all the feedback in one go before clocking out, then let Astra split it across a team of subagents with one shared deadline.

One night he sent five messages in eight minutes, and closed with this:

```
You can use subagents to divide and conquer. In total for all things you have 6.5h
```

- 45 minutes later he steered the same run from his phone:

```python
For the robot arm in the studio at the end of the 3D demo use imagegen if you
need to create a more realistic reference to then implement perfectly. Also
consider a more realistic depth of field
```

Five and a half hours in, both cuts and every other change were ready. In his words, all right on time.

> **What his agent team looked like:**

- one main thread in Persistent mode that owned the video and the deadline
- subagents inside that run for the separate pieces of feedback
- side chats for quick experiments, so the main agent didn't get confused
- parallel tasks on other machines for alternative scenes and the final 4K renders
- a separate music thread, @-mentioned from the main one, so the two could talk when edits landed

That's a foreman, workers on their own machines and a shared clock. The same shape as this guide, run by hand. Agent37 is how you get the "other machines" part without owning them.

> **8. A 24-hour rewrite with a question in the middle**

Jason from OpenAI gave Astra 24 hours to rewrite Instructor, his structured-output library.

The ask was one sentence: make v2.0.0 100x faster with half the code. The SDK went from 31,378 Python lines to 15,683.

![Figure 29](./images/figure-29.jpg)
*jason
@jxnlco
·
12月12日
回复 
@jxnlco
24 hours to rewrite Instructor

I asked for Instructor v2.0.0 to be 100× faster with half the code. The SDK shrank from 31,378 Python lines to 15,683. 

Mid-rewrite, I asked which bugs we kept fixing across providers. Codex checked old PRs and went right back to work.
显示更多
4
1
27*

The useful part is the steer. Mid-rewrite he asked which bugs they kept fixing across providers.

Codex went through old PRs, answered, and went right back to work. In prompt form:

```python
Goal: rewrite this library as v2.0.0. 100x faster, half the code.
Keep the public API. The full test suite is the finish line.
You have 24 hours.

(mid-run steer)
Before you go on: which bugs did we keep fixing across providers?
Check the old PRs, list them, make sure v2 can't have them, then carry on.
```

That question is the cheapest way to make a long run smarter: point it at its own history before it repeats it.

> **What the OpenAI team's prompts have in common:**

- a short AGENTS.md with conventions and boundaries, not recipes
- an outcome and a way to check it, not a list of steps
- a time budget written into the prompt
- subagents for parallel work, one deadline for all of them
- steering during the run instead of stopping it

The factory below is those five rules, made to run without you.

**12 prompts for your factory**

Now the prompts I use to run the factory. They follow the rules from the OpenAI team above.

The first three you'll use every night, the rest when you need them.

**1 · Foreman (Persistent mode, night/FOREMAN.md)**

```python
You are the foreman of a night shift. It is now {time}. Hard stop: 06:30.

Read night/queue.md. For each ticket with all four fields (outcome, constraints, verify, budget):
1. Write a brief to night/briefs/T-<id>.md: the outcome, the files likely involved, the verify command, what not to touch.
2. Run `node night.js start T-<id>` (or `bestof3` if mode says so). Never start more than CAPS.parallel at once.
3. Every 10 minutes run `node night.js status`. Do not read workers' code. Trust only exit codes and the ledger.
4. When a ticket is parked, read its NOTES.md and add one line to night/questions.md: what a human must decide.

Never edit application code yourself. Never change CAPS. At 06:30 stop dispatching, wait for running tickets, then stop.
```

**2 · Worker brief (sent by night.js, medium effort**

```python
Ticket {id}: {title}
Outcome: {outcome}
Constraints: {constraints}
Verify: {verify}   ← this must exit 0. Code will run it, not you.
Budget: {minutes} min, diff ≤ {lines} lines.

Work on branch night/{id}. Read AGENTS.md first.
Loop: change → run verify → fix. If verify still fails after 3 loops, or you need a decision that isn't in this brief, write what you tried and what you need to NOTES.md and stop.
When green: commit, push, and reply with one paragraph: what changed and what a reviewer should look at first.
```

**3 · Reviewer (fresh session on a fork, low effort)**

```python
You are reviewing one pull request. You did not write it.
Ticket: {ticket}
Run: git diff main...night/{id}

Answer one question: what would someone relying on this change implement or test wrongly?
Check: constraints respected, no tests weakened or deleted, no new `any` or skipped tests, no unrelated files.
Reply exactly:
PASS
or
FAIL
- file:line · what is wrong · what to do instead (max 5 items)
```

**4 · Ticket writer (run in the evening, on your notes)**

```python
Turn my notes below into night-shift tickets for night/queue.md.
Each ticket needs: outcome (a state, not an activity), constraints (paths not to touch), verify (one shell command that exits 0 only when done), budget (minutes, attempts, max diff lines), mode (single or best-of-3).
Reject anything without a verify command: list it under "needs a human" with the question to answer.
Max 8 tickets. Notes:
{notes}
```

**5 · Best-of-3 split (sent to forks 2 and 3)**

```python
You are attempt {n} of 3 on this ticket. Attempt 1 is taking the most obvious approach.
Take a genuinely different one: different library, different data flow, or a smaller change that solves the same outcome.
Same verify, same constraints, same budget. Say in your final reply which approach you took and why it might beat the obvious one.
```

**6 · Morning report (07:00 cron)**

```python
Write the morning report from night/ledger.jsonl and night/questions.md. Max 25 lines.
Order: 1) decisions I must make (from questions.md), 2) PRs ready, biggest diff first, with links, 3) best-of-3 winners and why they won (verify, diff, runtime), 4) parked tickets, one line each, 5) totals: tickets, PRs, parked, tokens, compute minutes.
Facts only from the ledger. If a number isn't in the ledger, write "not logged". Post it to #night-shift.
```

**7 · Parked ticket rescue (morning, with you)**

```python
Ticket {id} was parked overnight. Read night/briefs/{id}.md, the branch night/{id} and its NOTES.md.
Tell me in 5 lines: what was tried, where it got stuck, the one decision I need to make, and the smallest ticket that would finish it tonight.
```

**8 · Weekly gardening (Sunday cron)**

```python
Scan the repo against docs/style.md and docs/architecture.md.
Find up to 5 small drifts: dead exports, duplicated helpers, stale docs, inconsistent names.
For each, write a night-shift ticket with outcome, constraints, verify and a budget of 30 minutes and 300 lines. Append them to night/queue.md under "gardening". Do not change code.
```

**9 · AGENTS.md for the factory (run once per repo)**

```python
Write the night-shift section of AGENTS.md for this repo. Max 40 lines. It is a map, not a manual.
Include:
- the one command that proves a change is done (find it in package.json / Makefile / CI config)
- branch and PR rules: one ticket = one branch night/T-<id> = one PR
- paths no agent may touch (migrations, infra, secrets, generated code)
- the 3 working rules from the Codex system prompt (pushback, blockers, long runs), word for word
- "If you're stuck for 20 minutes, write what you tried to NOTES.md and stop."
- links to docs/architecture.md and docs/style.md instead of copying them
Then list anything in the current AGENTS.md that only exists to babysit older models, and propose deleting it.
```

**10 · Agent team in one Codex thread (daytime, no factory needed)**

```python
/persistent
You lead a small team of subagents on this task. You have {hours}h in total.
Task: {outcome}
Done when: {verify command} exits 0.

Split the work: one subagent maps the code and writes a plan to PLAN.md, two subagents build
separate parts of the plan on separate branches, one fresh subagent reviews each diff and tries to break it.
You don't write code. You assign, merge the branches, run the verify command and decide.
Every 30 minutes, post one line: what's done, what's left, time left.
If two subagents need the same file, finish one first. Stop 15 minutes before the deadline and report.
```

**11 · Bedtime feedback batch (send before you log off)**

```python
Here is all my feedback from today. Don't start yet, read all of it first.
{feedback 1}
{feedback 2}
{feedback 3}
Group it into independent tasks. Use subagents to divide and conquer.
In total for all things you have {hours}h. Finish the smallest tasks first,
so something is done even if a big one runs out of time.
At the end, leave one list: done, not done, and what you need me to decide.
```

**12 · Mid-run steer (when you check in from your phone)**

```python
Don't stop, just adjust.
1. How much time is left, and what will be done by then?
2. Which problem have you fixed more than once tonight? Check the ledger and old PRs.
   Make sure the next tickets can't hit it again.
3. {one new instruction, if any}
Then carry on.
```

1. 15 min: sign up on [Agent37](https://www.agent37.com/), create the foreman from agent37-codex, connect your OpenAI key or ChatGPT login
2. 20 min: write Dockerfile.worker, register it, warm one instance and snapshot it as night-worker
3. 15 min: copy night.js and CAPS, set the allow-list to GitHub, OpenAI and Agent37
4. 20 min: write five tickets with prompt 4, check every verify command by hand once
5. 5 min: add the 22:30 shift cron and the 07:00 report cron
6. 2 min: or open the terminal, type /persistent and paste prompt 1
7. morning: read parked tickets first, then the PRs, then merge

**Conclusion:**

A software factory isn't a model. It's a queue, a floor and a set of gates.

GPT-6.3 Astra brings the part nobody could buy a month ago: a model that keeps working through the night and still writes code a human can merge. Persistent mode gives the foreman the patience. The tickets give it edges.

[Agent37](https://www.agent37.com/docs/agents-api/crons.md) brings the parts that make it a factory and not a demo: an always-on box per worker, crons that wake a sleeping floor, forks for best-of-3, exec for gates, and a bill measured in cents.

Armin's 35 hours and Claire's 12 hours ran on the same model. The difference was edges.

Write five tickets tonight. Read five PRs tomorrow morning.

And if this saved you a weekend of wiring, follow me for the next one.
