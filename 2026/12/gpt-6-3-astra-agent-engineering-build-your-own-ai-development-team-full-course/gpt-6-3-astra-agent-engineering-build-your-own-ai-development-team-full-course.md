# GPT-6.3 Astra Agent Engineering: Build Your Own AI Development Team (Full Course)

- **Author:** beamnxw (@beamnxw)
- **Published:** 2026-12-11T19:11:38.000Z
- **Source:** https://x.com/beamnxw/status/2132619201038680210

![Cover](./images/cover.jpg)

---
**On December 11, OpenAI shipped GPT-6.3 Astra, and the workflow for building software with AI shifted into a completely different gear.**

OpenAI produced its own launch film directly out of the model, tripled usage limits on paid plans, and shipped a 1,050,000-token context window, native audio and video inspection, and a 24-hour Persistent mode inside Codex.

![方形资料图片](./images/figure-01.jpg)
*OpenAI
@OpenAI
·
12月11日
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
显示更多
3,782
1.6万
9.2万*

**Sam Altman** opened launch night with an unusually blunt message:

> **"GPT-6.3 Astra is here! Please forgive us for the last model. We are so back. Team really cooked."**

![Figure 2](./images/figure-02.jpg)
*Sam Altman
@sama
·
12月11日
GPT-6.3 Astra is here!

Please forgive us for the last model. We are so back. Team really cooked.

It made its own launch video and I love it.
引用
OpenAI
@OpenAI
·
12月11日
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
2,677
4,372
5.8万*

90% people still open a blank chat window, paste old rules from previous models, and burn through their weekly quota in twenty minutes.

When you wire Codex properly, GPT-6.3 Astra runs a focused 4-role development team directly inside your repository: an **Architect** that scopes milestones, a **Builder** that ships clean diffs, a **UI Reviewer** that checks live desktop and mobile screenshots in Chromium, and a **QA Verifier** that enforces every test gate before handoff.

You can set up the entire 7-file folder tonight in 15 minutes and launch your first overnight sprint before you go to sleep.

> Before we start, follow me for full video walkthroughs and weekly agent engineering playbooks:
> YouTube: [https://www.youtube.com/@beamnxw](https://www.youtube.com/@beamnxw)
> Substack: [https://substack.com/@beamnxw](https://substack.com/@beamnxw)

**Bookmark this article or paste the URL straight into Codex. Here is the 9-step course:**

- **Step 01:** Update Codex and verify you are actually on gpt-6.3-astra
- **Step 02:** Set up 3-lane model routing so your limits last all week
- **Step 03:** Write a lean AGENTS.md with OpenAI's 3 Codex rules
- **Step 04:** Architect your 4-role AI development team
- **Step 05:** Run the 1-prompt auto-scaffold in 90 seconds
- **Step 06:** Give your team Playwright eyes and visual self-checks
- **Step 07:** Launch your first overnight sprint in Persistent mode (∞)
- **Step 08:** 3 copy-paste team missions for tonight
- **Step 09 (Bonus):** Run your 24-hour team headless via the Responses API

**Step 01: Update Your Stack and Switch to GPT-6.3 Astra**

Before touching prompts or skills, verify you are running the new model. Old ChatGPT and Codex threads can stay pinned to gpt-6.2-astra.

OpenAI Codex lead Thibault Sottiaux confirmed that paid plans (Plus, Pro, Business) launched with **3x higher usage limits** compared to prior Astra models once you update the app or CLI.

![Figure 3](./images/figure-03.jpg)
*Tibo
@thsottiaux
·
12月11日
We are launching GPT-6.3 Astra with 3X the usage on paid plans compared to prior Astra models.

Update the desktop app or CLI to get access. Also comes with new persistent mode, where GPT-6.3 Astra will go further, explore more and potentially work for days on your hardest tasks.
引用
OpenAI Developers
@OpenAIDevs
·
12月11日
GPT-6.3 Astra is our new flagship model for coding, professional work, and design.

It’s better at understanding what you want, following your instructions, and explaining its work. It also natively understands audio and video.

GPT-6.3 Astra is our fastest frontier model to
1,004
913
1.1万*

**Run these four checks:**

1. **Update Codex CLI:** Run `npm i -g @openai/codex` (0.177.1 or newer). See the [openai/codex repo](https://github.com/openai/codex) for Homebrew or source installs.
2. **Open a fresh thread:** Confirm the picker shows GPT-6.3 Astra.
3. **Check exact specs:** Per the [GPT-6.3 Astra model docs](https://developers.openai.com/api/docs/models/gpt-6.3-astra) and [launch post](https://openai.com/index/introducing-gpt-6-3-astra/), gpt-6.3-astra has a **1,050,000-token context window** (up to 922,000 input), **128,000 max output tokens**, a **May 18, 2026** knowledge cutoff, and native audio plus agentic video input.
4. **Migrate existing projects:** Run OpenAI's command from the [migration guide](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra):

```plaintext
$openai-docs migrate this project to gpt-6.3-astra
```

![方形资料图片](./images/figure-04.jpg)
*OpenAI Developers
@OpenAIDevs
·
12月11日
GPT-6.3 Astra is our new flagship model for coding, professional work, and design.

It’s better at understanding what you want, following your instructions, and explaining its work. It also natively understands audio and video.

GPT-6.3 Astra is our fastest frontier model to
显示更多
400
1,762
1.2万*

**Step 02: Route Your Team Across 3 Lanes So Your Limits Last**

Running max reasoning effort on small edits drains your weekly quota fast. OpenAI's [Model Selection Guide](https://developers.openai.com/api/docs/guides/model-selection) maps neatly to a 3-lane split:

- **Lane 1: Fast Routine (gpt-6.2-sol)** for formatting, boilerplate scripts, and small PR fixes.
- **Lane 2: Daily Driver (gpt-6.3-astra at medium)** for multi-file features, debugging, UI builds, and reviews.
- **Lane 3: Overnight Sprints (gpt-6.3-astra Persistent ∞)** for multi-hour migrations, large refactors, and full-app builds.

Launch-week receipts prove why medium effort works so well. [@shownotover](https://x.com/@shownotover) tested gpt-6.3-astra on the $20 Codex plan at medium effort and clocked **3.4 million tokens**. [@TokenGremlin](https://x.com/@TokenGremlin) built a playable 3D game in 50 minutes using **2% of the $200 Pro plan quota**.

![Figure 5](./images/figure-05.jpg)
*shownotover
@shownotover
·
12月12日
🚨 I tested GPT-6.3 Astra on $20 Codex plan

I used medium effort 

I was expecting around 20 mins of usage

I got:

- 3.4 Million tokens!!!!!
- only 3% of weekly limit used!!
- $2 API usage 
- 40 minutes of work!!!!

That's GAME CHANGING!!!

I can use GPT-6.3 Astra for complete
显示更多
引用
shownotover
@shownotover
·
12月11日
NO!!!!

GPT-6.3 Astra was NOT able to beat Fable 5.2!!!

Anthropic keeps the Throne for 3rd year straight!!! 

I was so hopeful!!  x.com/shownotover/st…
96
51
1,223*

![Figure 6](./images/figure-06.jpg)
*Token Gremlin
@TokenGremlin
·
12月12日
I'm speechless. GPT-6.3 Astra built this game in 50 minutes, using 2% of the $200 Pro plan quota.

A war-torn European city in the middle of a storm, burning vehicles, volumetric fog, real-time reflections, and zombie hordes with 19-bone procedurally animated skeletons.

Astra
显示更多
470
963
8,821*

Keep medium as your default. Save high, xhigh, max, and Persistent ∞ for scoped milestones backed by automated tests.

**Step 03: Write a Lean AGENTS.md With OpenAI's 3 Official Codex Rules**

If you copied a 400-line AGENTS.md from an older model, trim it down today.

OpenAI engineer Eric Lim ([@ericlim](https://x.com/@ericlim)) shared four tips on launch day alongside the [Prompting Best Practices](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices) and [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra):

1. **Strip legacy instructions accumulated from older models while keeping architecture conventions and security boundaries.**
2. **Focus on desired outcome, constraints, and acceptance criteria so Codex picks the implementation steps.**
3. **Encourage Astra to challenge assumptions, investigate failures, and test alternatives within scope.**
4. **Start at medium effort and scale up only when complexity requires it.**

![Figure 7](./images/figure-07.jpg)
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
745*

Per the [ChatGPT AGENTS.md docs](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [agentsmd/agents.md](https://github.com/agentsmd/agents.md), Codex merges instructions top-down up to 32 KiB: ~/.codex/AGENTS.md (global) -> <repo-root>/AGENTS.md -> nested subfolder AGENTS.md.

Add the **3 exact rules from OpenAI's own Codex system prompt** shared during launch week:

![Figure 8](./images/figure-08.jpg)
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
800*

Drop this clean AGENTS.md template into your repo root:

```markdown
# Project AGENTS.md

## Stack & Commands
- Package manager: pnpm (never use npm or yarn)
- Dev server: pnpm dev
- Lint & typecheck: pnpm lint && pnpm typecheck
- Tests: pnpm test
- Build: pnpm build

## Team Execution Rules (OpenAI Codex Core)
1. On pushback: When the user challenges your work, evaluate the feedback on its merits. If your reasoning still holds, defend it. If you're unsure, investigate further. If you were wrong, acknowledge the specific mistake and correct it.
2. On blockers: If your chosen approach creates an obstacle causing you to stop or pause work, change your approach within the task scope and continue unless the user's instructions, an applicable policy, or a genuine technical dependency independently requires that condition.
3. On long runs: During ongoing work, aim to send a brief commentary update roughly every 60 seconds. Send the update at a natural time after the step you are working on. Then carry on with the task.

## Hard Boundaries
- Never read or print .env files, API keys, or credentials.
- Never run destructive database resets, force pushes, or external deploys without user confirmation.
- Stay inside repo scope. If an external call fails twice, log it in PROGRESS.md and use a testable mock.
- Leave lint, typecheck, and relevant tests green before handoff.
```

To clean an existing AGENTS.md, run this audit prompt in Codex:

```plaintext
Audit AGENTS.md and .agents/skills/ against OpenAI's GPT-6.3 Astra guidance:
- shorten skill triggers so each loads only when strictly relevant
- remove redundant reminders to run tests or read docs before every edit
- replace vague rules with explicit forbidden actions and exact verify commands
Propose a minimal diff and ask before deleting any security rule.
```

**Step 04: Architect Your 4-Role AI Development Team**

Mixing planning, coding, UI review, and final QA inside one giant prompt slows multi-hour runs down. Split your repo into **4 focused roles** using Codex skills and /subagents:

![Figure 9](./images/figure-09.jpg)

Create this exact 7-file structure in your project root:

```plaintext
your-project/
  AGENTS.md
  DONE.md
  PROGRESS.md
  .agents/
    skills/
      architect/SKILL.md
      builder/SKILL.md
      ui-reviewer/SKILL.md
      qa-verifier/SKILL.md
```

![Figure 10](./images/figure-10.jpg)

Following OpenAI's [openai/skills catalog](https://github.com/openai/skills), each SKILL.md uses a tight trigger description so Codex loads only the active role's rules:

**Role 1: Architect (.agents/skills/architect/SKILL.md)**

```markdown
---
name: architect
description: Trigger when scoping a feature, refactoring modules, or writing DONE.md before code edits begin.
---

# Architect
Read entry points, types, and existing tests before proposing edits.
Break work into testable milestones and write measurable checks into DONE.md.
Define file ownership boundaries for Builder and list edge cases.
```

**Role 2: Builder (.agents/skills/builder/SKILL.md)**

```markdown
---
name: builder
description: Trigger when writing code, fixing bugs, or executing milestones defined in DONE.md.
---

# Builder
Follow AGENTS.md commands and Architect boundaries strictly.
Ship minimal, clean diffs and reuse existing project helpers.
Run unit tests and typecheck per milestone; log updates to PROGRESS.md every 30m.
```

**Role 3: UI Reviewer (.agents/skills/ui-reviewer/SKILL.md)**

```markdown
---
name: ui-reviewer
description: Trigger after frontend edits to inspect live desktop/mobile screenshots and browser console logs.
---

# UI Reviewer
Open target routes in Playwright MCP at 1440x900 (desktop) and 390x844 (mobile).
Capture screenshots, inspect console errors, spacing, contrast, and overflow.
Fix visual bugs directly and capture fresh verification screenshots.
```

**Role 4: QA Verifier (.agents/skills/qa-verifier/SKILL.md)**

```markdown
---
name: qa-verifier
description: Trigger before final handoff to verify every DONE.md check, run full suites, and audit git diff.
---

# QA Verifier
Audit git status and git diff against AGENTS.md boundaries.
Run lint, typecheck, build, and full tests from scratch.
Mark DONE.md items PASS only with observed command output; log failures with exact repro steps.
```

**Parallel Testing With /subagents**

Codex can spawn isolated child agents in parallel and report back to your main thread. Run /subagents in Codex CLI to inspect or switch threads.

When torn between two designs or architectures, copy [@p_rabtsevich](https://x.com/@p_rabtsevich)'s workflow from his 617-subagent week: send Option A and Option B to separate subagents and review both live outputs side by side.

![Figure 11](./images/figure-11.jpg)
*Pavel Rabtsevich
@p_rabtsevich
·
12月12日
回复 
@p_rabtsevich
i ran 617 subagents that week

if you're torn between two ideas, you can ask Astra to give each one to a different agent and show you both versions side by side

i find it much easier to choose once i can actually see them

2/5
1
2
17*

**Step 05: The 1-Prompt Auto-Scaffold (Ready in 90 Seconds)**

Open Codex at your repo root on GPT-6.3 Astra (medium effort) and paste this prompt to generate all 7 files automatically:

```plaintext
Set up a 4-role AI development team in this repo for GPT-6.3 Astra.

First inspect the repo files (package.json, pyproject.toml, Cargo.toml, or config) to detect the stack. Then ask me 3 short questions in one message and wait:
1. Main goal for this repo over the next 7 days?
2. Exact build, lint, and test commands that must pass before handoff?
3. Any protected files, folders, or actions never to run automatically?

After I reply, create these files tailored to my repo:
- AGENTS.md (include OpenAI's 3 core Codex rules: On pushback, On blockers, On long runs, plus stack commands and boundaries)
- DONE.md (template with Outcome, Automated Checks, Visual Checks, Out of Scope)
- PROGRESS.md (table with Timestamp, Milestone, Status, Next Step)
- .agents/skills/architect/SKILL.md
- .agents/skills/builder/SKILL.md
- .agents/skills/ui-reviewer/SKILL.md
- .agents/skills/qa-verifier/SKILL.md

Keep every file concise and show me the final tree and wired commands.
```

**Step 06: Give Your Team Real Eyes (Playwright MCP + Video/Audio)**

Builders like [@theo](https://x.com/@theo) highlighted how clean GPT-6.3 Astra's UI builds look because the model verifies its own output visually.

![Figure 12](./images/figure-12.jpg)
*Theo - t3.gg
@theo
·
12月11日
I still cannot fathom how this model is so fkn good at design.
引用
Theo - t3.gg
@theo
·
12月11日
回复 @ignaciojb
It fucking SLAUGHTERS at design.
328
378
5,167*

OpenAI DevEx engineer Dominik Kundel ([@dkundel](https://x.com/@dkundel)) shipped a full custom renderer from a single 6-hour Persistent prompt by letting Astra inspect its own frames and fix visual bugs autonomously.

![Figure 13](./images/figure-13.jpg)
*dominik kundel
@dkundel
·
12月12日
This was a single prompt with GPT-6.3 Astra on Persistent and a 6h budget. The entire renderer is built from scratch.

👇 Full prompt 👇

Can you render a 40 second clip of driving through a sparse forest it was shot from the inside of a car from the POV of the driver. The sun is
显示更多
68
159
1,460*

Give your **UI Reviewer** live browser vision in one command using Microsoft's [playwright-mcp](https://github.com/microsoft/playwright-mcp):

```bash
codex mcp add playwright -- npx @playwright/mcp@latest
```

Now UI Reviewer opens your app in real Chromium, checks console errors, snaps desktop (1440x900) and mobile (390x844) screenshots, and fixes broken layouts before handoff.

For recorded bug reports or user calls, GPT-6.3 Astra also processes video and audio natively (video_read and input_audio), covered in the [Video Understanding Guide](https://developers.openai.com/api/docs/guides/tools-video-understanding). Drop an .mp4 screen capture into Codex and let Builder reproduce the exact failing timestamp.

**Step 07: Run Your First Overnight Sprint in Persistent Mode (∞)**

In Codex App or ChatGPT Desktop, click the **infinity button (∞)** next to the reasoning effort slider (or use /persistent). As [@OpenAIDevs](https://x.com/@OpenAIDevs) and Codex engineer Eric Provencher ([@pvncher](https://x.com/@pvncher)) noted on launch day, Persistent mode runs continuously for up to 24 hours, testing hypotheses and self-correcting until your checks pass.

![方形资料图片](./images/figure-14.jpg)
*OpenAI Developers
@OpenAIDevs
·
12月11日
回复 
@OpenAIDevs
With the new persistent mode in Codex and the API, set a deadline or let GPT-6.3 Astra work uninterrupted until the task is done.

Use it to migrate a large codebase, simulate thousands of ways people might use your app, or take on projects that you’d normally stay up all night
显示更多
51
74
750*

![Figure 15](./images/figure-15.jpg)
*eric provencher
@pvncher
·
12月11日
Give this a read before trying persistent mode with Astra 6.3! It's a new way to work that replaces goal mode, and with an open ended task it can keep working indefinitely!

Try it for your most ambitious or creative tasks!
Long-running work | ChatGPT Learn
来自 learn.chatgpt.com
36
104
1,104*

Follow these four rules from OpenAI's [Long-Running Work docs](https://learn.chatgpt.com/docs/long-running-work) so you wake up to finished code:

![Figure 16](./images/figure-16.jpg)

1. **Put hard checks in DONE.md first:** Replace vague prompts like *"improve the dashboard"* with testable gates (*"4 routes return 200, zero horizontal scroll at 390px, pnpm test exits 0"*).
2. **Log PROGRESS.md every 30 minutes:** If usage limits pause the run overnight, you see the exact completed milestones immediately.
3. **Set a bounded budget:** Start with 4 to 8 hours, matching [@dkundel](https://x.com/@dkundel)'s 6-hour build or [@clairevo](https://x.com/@clairevo)'s 12-hour 250k-line cleanup.
4. **Steer mid-flight without resetting:** Check PROGRESS.md from your laptop or phone and send a short correction tied to the active milestone.

![Figure 17](./images/figure-17.jpg)
*claire vo 🖤
@clairevo
·
12月11日
回复 
@clairevo
YES of course I also did *real* engineering, including ripping 250,000 lines of code out of my repos by letting gpt-6.3 + codex persistent mode run for 12 hours
4
79*

**Step 08: 3 Copy-Paste Team Missions You Can Run Tonight**

**Mission 1: Ship an MVP Feature or Landing Page End-to-End**

```plaintext
Run our 4-role team (Architect -> Builder -> UI Reviewer -> QA Verifier) to ship [FEATURE OR PAGE].

Outcome:
- [User flow, routes, and visual layout]
- Responsive at 1440px desktop and 390px mobile

Constraints:
- Follow AGENTS.md inside [target directories]. Do not alter DB schemas or auth routes without asking.

Verification (write to DONE.md first):
- pnpm lint, pnpm typecheck, and pnpm build exit 0
- Playwright MCP screenshots show 0 console errors on desktop and mobile
- Regression tests cover the happy path and 2 edge cases

Log PROGRESS.md every 30 minutes. Report exact command outputs and screenshot paths when all checks pass.
```

**Mission 2: Overnight Repo Cleanup and Dead-Code Purge**

```plaintext
Run Architect, Builder, and QA Verifier on a [6-hour] budget.

Outcome:
- Find unused files, dead exports, duplicate helpers, and outdated packages across [src/].
- Remove dead code safely in staged batches, running tests after each module.

Constraints:
- Verify dynamic imports, CI scripts, and config references before deleting anything. Never touch .env files.

Verification:
- Full test suite passes after every batch and at final handoff
- Removed line count and build delta logged in PROGRESS.md
```

**Mission 3: Parallel A/B Prototype Showdown**

```plaintext
Use Codex subagents to build two competing implementations for [COMPONENT OR FLOW] side by side.

Subagent A (route /preview-a): [Minimal fast server-rendered version]
Subagent B (route /preview-b): [Interactive client-rich version]

Rules:
- Both must pass typecheck and render cleanly.
- UI Reviewer captures Playwright screenshots of both at 1440x900 and 390x844.
- Return a side-by-side summary (tradeoffs, bundle impact, screenshot paths) so I can pick the winner.
```

**Step 09 (Bonus): Automate Your 24-Hour Team via the OpenAI Responses API**

To trigger 24-hour runs from CI/CD or Python scripts, use the [Persistent Reasoning API](https://developers.openai.com/api/docs/guides/persistent-reasoning) and [Reasoning Guide](https://developers.openai.com/api/docs/guides/reasoning). Persistent mode requires background=True, tools=[{"type": "clock"}], and omitting fixed reasoning.effort:

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-6.3-astra",
    background=True,
    tools=[{"type": "clock"}],
    reasoning={"experimental": {"persistent": {"deadline": "24h"}}},
    input=(
        "Follow AGENTS.md and DONE.md in this repo. "
        "Refactor the billing webhook handler, add regression tests, "
        "and log milestones to PROGRESS.md."
    ),
)

print(response.id, response.status)
```

Avoid **3 silent API traps** from the [GPT-6.3 Astra migration docs](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra) and [Changelog](https://developers.openai.com/api/docs/changelog):

1. **Never send effort: "none":** Valid levels are low, medium, high, xhigh, max. Passing "none" throws HTTP 400.
2. **Never combine reasoning.effort with persistent:** Omit fixed effort in persistent calls.
3. **Drop mode: "pro" and service_tier: "ultrafast":** mode is removed and "ultrafast" is unsupported (use "fast" or omit).

For automated audio or video audits in the same pipeline, pair gpt-6.3-astra with native input_audio via the [Audio Understanding Guide](https://developers.openai.com/api/docs/guides/audio-understanding).

**Your Evening Checklist (15 Minutes to Launch)**

1. Run `npm i -g @openai/codex` and open a fresh GPT-6.3 Astra session (medium).
2. Add Playwright MCP: `codex mcp add playwright -- npx @playwright/mcp@latest`.
3. Paste the **Step 05 Auto-Scaffold Prompt** to generate all 7 files.
4. Pick a mission from **Step 08**, write 3 checks in DONE.md, click **∞**, and let your team ship overnight.

**Bookmark this article** so every template and prompt stays one click away, or paste the link straight into Codex to wire your repo tonight.

Follow for more agent engineering breakdowns, video walkthroughs, and weekly playbooks:

- YouTube: [https://www.youtube.com/@beamnxw](https://www.youtube.com/@beamnxw)
- Substack: [https://substack.com/@beamnxw](https://substack.com/@beamnxw)
- X: [@beamnxw](https://x.com/beamnxw)

![Figure 18](./images/figure-18.png)
