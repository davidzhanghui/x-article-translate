# Gemini 4 Neon: Build an AI Agent team with the best Google model in 8 Steps ( Full-course )

- **Author:** Movez (@0xMovez)
- **Published:** 2026-11-18T21:35:30.000Z
- **Source:** https://x.com/0xMovez/status/2125577359269019791

![Cover](./images/cover.jpg)

---

**Gemini 4 Neon is the most underrated AI model of the month, and 99% of people are running it at a third of its power**

- half of them tried it in a chat window, got a decent answer and went back to Claude
- the other half run it solo on xhigh and watch their quota disappear by lunch

**Google shipped the model on November 18:**

![方形资料图片](./images/figure-01.jpg)
*Google AI
@GoogleAI
·
11月19日
Meet Gemini 4 Neon — our newest model that brings frontier-level intelligence with fast end-to-end task completion across complex software engineering, knowledge work, and science workflows.

Neon brings frontier-level performance to your everyday work and is built to handle
显示更多
123
347
3,345
405万*

> Before the alpha, follow my Substack for more: [substack.com/@0xmovez](https://substack.com/@0xmovez)

If you think Neon is just Google's cheaper answer to Opus, you're not alone. I thought the same

But Neon wasn't built to be a chatbot. Google built it to be the boss of a team: plan the work, hand it out, check it, sign off

Google's own numbers: the same model scores **12.8%** on SWE-sweep alone and **39.0%** inside its team harness. Same weights, 3x the result

Theo ran it that way. In under 10 hours his Neon swarm beat a result another model had chased for 7+ days: a 5.95x smaller binary and a 48.6% faster test suite

**In this article, I'll show you exactly how:**

- the 4 ways to get Neon, including the $19.99 plan and an API key route for Workspace accounts
- the Orchestrator setting that pairs Neon with workers at half its price
- your whole AI team written into one folder: planner, workers, verifier
- the /swarm prompt whose verifier caught 2 wrong findings before they shipped
- Gemini's newest tools (video, audio and docs as tool results, shipped Nov 23) inside Claude Code and Codex
- the same team as code with ADK, and a motion design studio on top
- 9 copy-paste prompts

One evening of setup. So bookmark this, you'll come back to it

## The map: who does what on a Neon team

Google's own launch post describes the intended setup in one line: a fast, high-judgment Orchestrator directing parallel Hydrogen subagents.

![Figure 2](./images/figure-02.jpg)
*The full team. Numbers follow one run: prompt in (1), briefs out (2), workers report to the verifier (3), tools on demand (4), verified result (5), back to you (6).*

Here are the seats:

- **Gemini 4 Neon (High) -** reads the repo, writes briefs, repairs the plan when a worker gets stuck, signs off.
- **Gemini 4 Hydrogen -** one scoped job each, own working copy, sleep for free until mentioned.
- **Different model, fresh context -**checks paths, line numbers, tests. Different model so it doesn't share the workers' blind spots.
- **gemini-api CLI -** deep Research, images, video, voice, music. Any agent with a shell can call it.

01. Install and pick your seat

**Neon reaches you through four doors, and the one you choose decides how you pay.**

- The Antigravity app and the agy CLI bill against your AI Pro or Ultra quota.
- T3 Code drives the same Antigravity runtime through ACP, so it also uses your subscription.

The Gemini API and ADK bill per token. Pick one main seat now. You can add the others later without redoing anything, because they all read the same .agents/ folder and AGENTS.md.

> Option A · Antigravity app or CLI (subscription):

The desktop app is the easiest place to see a swarm. The CLI is the one you want on a server or over SSH.

![Figure 3](./images/figure-03.jpg)
*Install, version check, and the session header with the Orchestrator selected. Built from the Antigravity CLI docs.*

Install the CLI either way, it is two minutes:

```python
# macOS / Linux (installs to ~/.local/bin/agy)
curl -fsSL https://antigravity.google/cli/install.sh | bash

# Windows PowerShell
irm https://antigravity.google/cli/install.ps1 | iex

# check and start
agy --version
agy
```

In the app: **New Project → Add Folder → Create**, then pick **Local** or **New worktree** as the mode. On first launch it offers

**Bring over my setup from other Agentic Developer Tools**. Say yes if you already have MCP servers, skills or rules in Claude Code, Codex, Cursor or Gemini CLI. It imports them instead of making you copy files by hand.

> Option B · API key instead of a subscription

If you are on a Workspace account that can't buy AI Pro (the exact wall Richie hit, below), run the CLI on a paid Gemini API key.

Put this in ~/.gemini/antigravity-cli/settings.json:

```python
{ "modelProvider": "gemini" }
```

```python
export GEMINI_API_KEY="your-key"
agy   # header should now say "Gemini API key"
```

![Figure 4](./images/figure-04.jpg)
*Richie
@richiemcilroy
·
11月24日
OK. I give in. What’s the best way to use Gemini 4 Neon in T3 Code, with the best usage?

I haven’t used a Gemini model since Cursor was a thing. The previous attempt before this, I had to login to some random Google “App Studio” website or something like that, which required a
显示更多
16
1
36
9,746*

> Option C · T3 Code (all labs in one window)

Covered properly in Step 5.

If T3 Code is already your daily driver, start there: **Settings → Providers → Antigravity**, install the runtime, sign in. Neon shows up in the same model list as your Claude and GPT seats.

![Figure 5](./images/figure-05.jpg)

In Antigravity, Neon is rolling out to paid Google AI Pro and Ultra subscribers (and enterprise through Gemini for business).

**/swarm** itself works on all plans, so on a free plan you can still learn the workflow on the models you do see, then switch the Orchestrator to Neon once you upgrade.

02. Set the brain: Orchestrator and thinking levels

**The single most important setting is not a prompt. It is choosing "Orchestrator" in the model picker.**

![Figure 6](./images/figure-06.jpg)

Orchestrator runs two models in one session: Neon as the planner, Hydrogen as the executor. When Hydrogen hits friction, it hands control back to Neon to inspect the state, repair the plan and resume.

You get Neon's judgment on the decisions and Hydrogen's price on the keystrokes.

Pick the pair

1. Open the model picker under the chat box and choose **Orchestrator · Gemini 4 Neon High**.
2. To change the pair, go to **Settings → Models → Orchestrator Settings**. Planner options are Gemini 4 Neon (default), Carbon, Argon and Claude Opus 5.5. Executor options are Gemini 4 Hydrogen (default) and Claude Sonnet 5.5.
3. Leave the defaults for your first week. Swap the planner to Carbon only for multi-day, long-horizon work.

## Pick the thinking level by the job:

Neon has four levels: low, medium, high (default) and xhigh.

The old knobs are gone. Send thinking_budget or MINIMAL to the API and you get an HTTP 400, so delete them from any code you are migrating from Gemini 3.x.

![Figure 7](./images/figure-07.png)

The cost curve is steeper than it looks. Adam Holter put cost per task relative to low at 1x, 2.5x, 5x and 8.6x.

Going from high to xhigh costs about 72% more per task and buys +4.3 on Terminal-Bench Science, +1.1 on FrontierCode, +0.1 on AutomationBench, and actually loses 5.4 points on GDP.pdf.

Philipp Schmid from Google DeepMind gave the rule I use:

![Figure 8](./images/figure-08.jpg)
*Philipp Schmid
@_philschmid
·
11月23日
Gemini 4 Neon thinking effort defaults:

- Medium: quick back-and-forth when I'm in the loop
- High: daily driver for coding and agents
- xHigh: architecture, debugging and deep reasoning

Start on High. Save xhigh for evaluation, debugging, testing, and long-running tasks.
122
62
1,515
8.7万*

03. Write the team into .agents/

A swarm without written rules re-learns your repo on every run. Antigravity reads a fixed set of files before any agent starts, so this is where your team actually lives.

It loads AGENTS.md and GEMINI.md from the repo root and parent folders, plus everything in .agents/. Personal defaults go in ~/.gemini/config/.

> The folder:

```python
your-repo/
├── AGENTS.md                 # shared rules: every agent, every tool
├── GEMINI.md                 # Gemini-only notes (optional)
└── .agents/
    ├── agents/               # custom subagents, one .md each
    │   ├── planner.md
    │   ├── implementer.md
    │   ├── verifier.md
    │   └── motion-designer.md
    ├── rules/*.md
    ├── skills/<name>/SKILL.md
    ├── hooks.json
    └── mcp_config.json
```

Antigravity scans one level deep. A subagent can also live in .agents/agents/<name>/agent.md if it needs helper files next to it.

> **AGENTS.md: write it for a swarm, not for a person**

The swarm posts briefs with three parts: what a worker owns, what it must not touch, and when it is done.

Write your rules in the same shape and every brief inherits them.

```python
# AGENTS.md

## Project
<one paragraph: what this repo is, stack, how to run it>

## Commands (agents may run these without asking)
- install: pnpm install
- test: pnpm test
- typecheck: pnpm tsc --noEmit
- lint: pnpm lint

## Ownership
- app/(marketing)/  → landing work only
- content/          → copy only, Markdown
- lib/billing/      → nobody edits without @verifier sign-off

## Done means
- tests and typecheck pass
- every claim in a report has a repo-relative path + 1-based line number
- post "@verifier [done]" with a summary under 15 lines

## Never
- push, deploy or touch .env*
- rewrite files outside your owned paths
- invent numbers: if you did not measure it, say "not measured"
```

> **Custom subagents**

Each file is YAML frontmatter plus a system prompt. Only name and description are required.

Here is the verifier I use, because it is the one that pays for itself:

```python
---
name: verifier
description: Read-only reviewer. Checks every path, line number and test claim in worker reports before anything is accepted.
tools: [view_file, grep_search, find_by_name, run_command]
model: pro
commandExecutionPolicy: sandbox
skills: [skills/test-runner]
---
You review, you never edit.
For each report you receive:
1. Open every file path cited. If a path or 1-based line number is wrong, reply to the author with the exact mismatch.
2. Re-run the commands the worker claims passed (test, typecheck). Paste the last 20 lines of output.
3. Flag any number that has no command or file behind it.
Only post "[accepted]" when all three hold. Otherwise post "[rejected]" with a numbered list of fixes.
```

The other fields worth knowing: mainAgent and subagent (where it can be used), mcpServers, and commandExecutionPolicy with off, auto, eager or sandbox (the default). Keep workers on sandbox until you trust them.

![Figure 9](./images/figure-09.jpg)

Open **Customizations** in the sidebar. Your four agents appear under Agents. Type [@verifier](https://x.com/@verifier) check README.md in chat and it should answer in its own context.

04. Run your first verified /swarm

**Type /swarm, press Tab, then describe the work as separate tracks plus a verifier.** Your conversation becomes [@coordinator](https://x.com/@coordinator).

![Figure 10](./images/figure-10.jpg)

It inspects the repo for about a minute, spawns named workers, and posts a public brief to each one on a shared board. Workers that are standing by burn no tokens. You watch the board, not twelve chat tabs.

![Figure 11](./images/figure-11.jpg)
*Kevin Hou
@kevinhou22
·
11月24日
If you haven’t tried /swarm with neon and orchestrator, you’re missing out

quota reset just now so it’s the perfect time to try it out
81
107
1,661
13万*

Your first swarm should not edit anything.

This is the exact prompt Flavio Copes ran on his own site after Kevin Hou recommended it, and it is a great template because it names the files, the output format and the verifier's job:

```python
/swarm Audit three areas of flaviocopes.com with separate read-only workers:
(1) scripts/check-internal-links.mjs and recent drafts for broken internal links,
(2) scripts/audit-images.mjs and public/images/ for oversized or unused assets,
(3) scripts/build-site.mjs and package.json for the biggest build-time bottlenecks.
Have a verifier cross-check every reported file path and line number,
then post one ranked summary on the board.
```

Swap in your own three areas. Keep the shape: numbered tracks, read-only, verifier checks paths and lines, one ranked summary.

![Figure 12](./images/figure-12.jpg)

## What actually happened in that run

Five members spawned: [@links](https://x.com/@links)-auditor, [@images](https://x.com/@images)-auditor, [@build](https://x.com/@build)-auditor, [@verifier](https://x.com/@verifier) and [@monitor](https://x.com/@monitor), all on gemini-4-hydrogen.

The workers reported back. Then the verifier flagged two wrong claims in report #7. The links auditor posted a corrected report 9 minutes 42 seconds later, the verifier signed off, and the coordinator posted a ranked 10-item summary as post #14.

![Figure 13](./images/figure-13.jpg)

The findings were real: 233 MiB of unused or shadowed assets, an image audit script that missed 3,021 of 3,646 images, a link checker blind to 79 paid apps, and a build running at concurrency 2 across roughly 8,721 artifacts.

![Figure 14](./images/figure-14.jpg)

A single chat would have reported the first two confidently and never checked them.

> Then let it write code

Once the read-only run looks right, give it ownership. Two prompts adapted from the Antigravity docs:

```python
/swarm Add input validation to the three API handlers in src/routes/users.ts,
src/routes/orders.ts and src/routes/products.ts. Give each handler its own worker,
add tests next to each handler, and have a verifier run npm test when they finish.
```

```python
/swarm Add retry with exponential backoff to the HTTP client in pkg/httpclient
and the webhook sender in pkg/webhooks. Run the verifier on a different model
than the workers, and have it check for race conditions and run go test -race ./...
```

That second line matters. By default workers run on the same model as your conversation.

Asking for the verifier on a different model gives you a second opinion that doesn't share the workers' blind spots.

05. Mix labs inside T3 Code

The best Neon setups I found don't use Neon for everything. They give it the seats it wins and hand the rest to other labs, all through their own subscriptions.

T3 Code makes that easy because it runs each lab's native harness side by side: Claude Code, Codex, and now Antigravity through the official ACP agent (t3dotgg's PR #9348).

![Figure 15](./images/figure-15.jpg)
*Theo - t3.gg
@theo
·
11月19日
With yet another unexpectedly good model drop, I'm so thankful to be in T3 Code.

- Fable leading implementation
- GPT-6.2 Astra as a playtester
- Gemini 4 Neon as the exclusive copy writer

All using their native harnesses and subscriptions :)
187
82
3,991
21万*

Theo's casting is deliberate. Neon writes well and follows negative instructions. He tested it by telling it to ignore a skill's writing style and it did.

In code review it gave him 21 valid findings, 5 minor and 0 wrong. But in architecture questions it got 10 of 72 claims wrong. So: Neon writes and reviews, another model leads implementation, a third plays the user.

And it isn't only T3 Code. Neon is pulling people over from other editors too:

![Figure 16](./images/figure-16.jpg)
*lauren
@poteto
·
11月25日
never thought i'd say this but i am now daily driving gemini neon in cursor

it's a good model
736
790
1.8万
99万*

> Connect Antigravity:

1. **Settings → Providers**, enable **Antigravity**, click install runtime (Antigravity 1.5+ required, 1.5.12 recommended, about 1.25 GiB).
2. **Sign in** with one of four methods: Google account, Gemini Enterprise, Gemini API key, or Agent Platform (Vertex). Workspace users who can't buy AI Pro should use the API key or Enterprise route.
3. Pick Gemini 4 Neon in the model list. The thinking level selector sits right beside it.
4. Native commands pass through: /plan, /compact, /goal. Skills load from .agents/skills, the same folder as Step 3.

![Figure 17](./images/figure-17.jpg)

> A casting that works:

- **Planner and reviewer:** Neon on High. Strong judgment, good writing, cheap enough to run on every PR.
- **Bulk implementation:** Hydrogen through the Orchestrator, or your Claude seat if you already pay for it.
- **Playtester:** a different lab entirely. It should not have read the plan.
- **3D and shader-heavy work:** not Neon as the only model. Theo called its 3D output weak, and the swarm demos that look great have a human-specified look.

Theo's setup story is the best proof of the "team" idea: he had Neon set up Antigravity with auth on his Windows machine, verify it inside T3 Code, and notify another thread, in 8 minutes.

While doing that it found that T3 Code's Antigravity adapter was dropping html_render frames, worked around it and opened a PR.

06. Give every agent Gemini's tools

**Two things shipped in the last 72 hours that change what a Neon team can touch.**

On Nov 23 the Gemini API started accepting video, audio and documents as function results. And on Nov 24 Google's open-source gemini-api CLI went viral, so now your Claude Code or Codex agent can call Gemini's whole media stack from its shell.

![Figure 18](./images/figure-18.jpg)
*青山
@lbang_2580
·
11月24日
再见了Antigravity ！！！😱😱

谷歌刚刚开源了 gemini-api-cli：纯 Go、零依赖、单文件。

作用就一句：让你手上的 Claude Code、Codex 能顺手调 Gemini。

生图、啃 PDF、后台跑调研，都是一行命令的事。

不切窗口、不换客户端、不用把上下文重讲一遍。工具终于开始适应人了😤
显示更多
GitHub - google-gemini/gemini-api-cli: An (experimental) CLI for the Gemini API
来自 github.com
233
476
4,617
48万*

The headline is wrong in a useful way. It's not goodbye to Antigravity. It's that the Gemini half of your team no longer has to live inside Antigravity.

> Install gemini-api (v0.5.0, Nov 20):

```python
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
# Windows PowerShell
iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
# or with Go
go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest

# store the key in your OS keychain, then check
gemini-api configure --api-key "YOUR_API_KEY"
gemini-api whoami
gemini-api generate "Hello from my agent" --dry-run
```

> Teach your agent it exists:

Paste this block from the README into AGENTS.md, CLAUDE.md or .cursorrules:

```python
You have access to gemini-api through the shell.
Use it to call Gemini models, generate or edit media, analyze files, or launch managed agents.
1. Inspect --help or --usage to choose a command, and --schema when building a --body JSON payload.
2. Preview API calls with --dry-run (or --dry-run --output-format json).
3. For discrete JSON output or --jq filtering on streaming commands (generate, agent run, agent status --stream), pass --stream=false --output-format json (--background on agent run returns a single interaction without streaming unless --stream is passed).
4. Capture returned file paths (from media commands) and interaction IDs (from agent/model runs) to continue multi-step tasks.
```

It is stateless by design. Your agent owns the plan and the context; gemini-api just makes the call and returns a file path or an interaction ID.

The commands your team will use most:

```python
# background Deep Research, returns an ID immediately
ID=$(gemini-api agent run "Research competing pricing pages for dev tools and cite sources" \
  --agent deep-research-preview-04-2026 --background --jq '.id')
gemini-api agent status "$ID" --stream=false --output-format json

# read a PDF / compare screenshots
gemini-api analyze --input product-brief.pdf "What should we build first, and why?" > plan.md
gemini-api analyze --input before.png --input after.png "Summarize the visual design changes"

# media: Nano Banana 2.1, Omni 1.2 Flash, 3.8 Flash TTS, Lyria
gemini-api image "A friendly robot mascot, soft studio lighting" --out ./assets/mascot.jpg
gemini-api video "A slow camera move through a sunlit workshop" --out ./assets/
gemini-api tts "Welcome. Let's build something together." --out ./assets/welcome.wav
gemini-api music "Warm ambient music for a product walkthrough" --out ./assets/
```

## The Nov 23 release: tools can return video

![Figure 19](./images/figure-19.jpg)
*Philipp Schmid
@_philschmid
·
11月24日
Gemini 4 Neon can now natively read video and audio chunks from tools or subagents! Today we are rolling out document, audio, video function results in the Gemini API. 🚀

Function calling support now all native modalities, bringing tool use closer to native user inputs. Some
显示更多
138
199
2,379
12万*

Before this, a tool could only hand Neon text. Now a UI subagent can record a bug as an mp4 and return it as the function result, and Neon watches the clip itself instead of reading someone's description of it.

![Figure 20](./images/figure-20.png)

Same for a call recording, a .docx spec or a spreadsheet tab. The rule that makes it work: keep the media *inside* the tool result. Don't paste it back as a new user turn, or you break the function-call chain.

07. Ship the team as code with ADK

Antigravity is where you run the team for yourself. When the team has to run for other people (a Slack bot, a nightly job, an API), you rebuild the same graph in ADK 2.0 and deploy it to Cloud Run.

![Figure 21](./images/figure-21.png)

The model roles stay the same: Neon plans and verifies, Hydrogen workers fan out, and a conditional edge sends rejected work back.

> The smallest useful handoff: Interactions API:

Straight from Google's Neon developer guide. Neon plans, then Hydrogen picks up the same thread through previous_interaction_id, so you don't resend the plan:

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

plan_turn = client.interactions.create(
    model="gemini-4-neon",
    input="Design a 3-step plan to migrate our REST order service to gRPC in Go.",
    store=True,
)
exec_turn = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Implement step 1 (.proto service definition) from the plan.",
    previous_interaction_id=plan_turn.id,
)
print(exec_turn.output_text)
```

> The full graph: ADK 2.0 Workflow:

ADK 2.0 workflows are edges between nodes. A tuple fans out, a JoinNode waits for every branch and hands the next node a dict keyed by node name, and a dict of routes makes an edge conditional.

Loops are allowed as long as the edge back is conditional. Here is the team as a sketch you can adapt (check names against the ADK docs for your version):

```python
from pydantic import BaseModel
from google.adk import Agent, Workflow, Event
from google.adk.workflow import START, JoinNode
from google.genai import types

HIGH = types.GenerateContentConfig(thinking_config=types.ThinkingConfig(thinking_level="HIGH"))

class Verdict(BaseModel):
    accepted: bool
    fixes: list[str]

planner = Agent(name="planner", model="gemini-4-neon", generate_content_config=HIGH,
    instruction="Split the request into api, ui and tests briefs. Each brief: owns / must not touch / done.")
worker_api   = Agent(name="worker_api",   model="gemini-4-hydrogen", instruction="Do only the api brief.")
worker_ui    = Agent(name="worker_ui",    model="gemini-4-hydrogen", instruction="Do only the ui brief.")
worker_tests = Agent(name="worker_tests", model="gemini-4-hydrogen", instruction="Do only the tests brief.")
join = JoinNode(name="join")
verifier = Agent(name="verifier", model="gemini-4-neon", generate_content_config=HIGH,
    output_schema=Verdict, instruction="Check every claim against the code. Reject anything unverified.")

def check(node_input: Verdict):
    yield Event(route="pass" if node_input.accepted else "revise")

def respond(node_input):
    return "Done. Summary for the user."

root_agent = Workflow(
    name="neon_team",
    edges=[
        (START, planner, (worker_api, worker_ui, worker_tests), join, verifier, check),
        (check, {"pass": respond, "revise": planner}),
    ],
)
```

Inside a workflow, an Agent node defaults to mode="single_turn", meaning it doesn't see the previous conversation.

That is exactly what you want for workers: a clean brief, no leftover context. If you'd rather drive an actual Antigravity agent from ADK, there's AntigravityAgent in google.adk.labs.antigravity.

08. Turn it into a motion design studio

The most shared Neon demos this week weren't apps, they were videos. And every good one was code: a single HTML file with Canvas, Three.js or WebGL, rendered to frames.

![Figure 22](./images/figure-22.jpg)

That makes motion design a perfect job for a team, because a film written as code can be verified like code: duration, beats on cuts, no audio clipping.

> What the creators actually typed:

- [**@IshanJX**](https://x.com/@IshanJX) **(Extra Effort):** "Build a 15s 60FPS motion graphics showreel in one pure code file (HTML/CSS/JS + WebGL/Canvas). Zero external libraries or assets. Go all out with 3D camera transitions, kinetic typography, procedural shaders, physics particles, and beat-synced SFX."
- [**@atomtanstudio**](https://x.com/@atomtanstudio)**:** "Using only code create a dynamic motion graphics video introducing Gemini 4 Neon to the world... Go all out. No external assets."
- [**@cfenghub**](https://x.com/@cfenghub) had Neon write its own prompt, then the film: a single-page Three.js + GLSL ad, 15 seconds, bright high-key launch style, Gemini gradients. Zero human edits.
- [**@Jonathascosta89**](https://x.com/@Jonathascosta89) on XHIGH gave it just a project folder and "make a presentation video of my project". Nothing else.

![Figure 23](./images/figure-23.jpg)
*AshutoshShrivastava
@ai_for_success
·
11月20日
Gemini 4 Neon is wild 🔥🔥 

I gave it one single static image and just asked it to animate it in Three.js. Nothing else.

On its own, it downloaded Depth Anything V2 Large from Hugging Face, ran it locally on my Mac to generate a depth map, sliced the image into layers and
显示更多
95
211
2,496
16万*

That rain scene is the pattern to steal. Nobody told Neon to fetch a depth model.

It decided the image needed depth, got Depth Anything V2 Large, ran it locally, and built the layers. Give a team a goal and a verifier, and it builds its own tools.

![Figure 24](./images/figure-24.jpg)
*のえる｜AI動画クリエイター
@noel_ai_lab
·
11月19日
翻译自 日语
显示原文
Gemini 4 Neonに「3つのモデルの説明をモーショングラフィックスで動画作って」と丸投げした结果。  
一发就甩出来，成型到这个程度。成型是成型了… 不过怎么说呢，感觉这种视频就是“品味”不足啊w  
不指定颜色的话，大多会变成这种风格w
显示更多
2
2
13
2,020*

Noel's complaint is fair, and it's a brief problem. Neon defaults to its own gradients when you give it none. Put brand tokens and beat timings in the brief and the "sense" comes back.

> The pipeline:

![Figure 25](./images/figure-25.png)

As a swarm, it looks like this. Save the brief as film/brief.md first:

```python
/swarm Make a 20-second launch film for this repo from film/brief.md.
Workers:
(1) @film writes film/film.html: one file, Canvas + Three.js, no external assets,
    exposes window.seek(t) so frames can be rendered deterministically.
(2) @copy writes film/script.md: 4 lines of voiceover, max 9 words each, timed to the beats in the brief.
(3) @sound runs: gemini-api tts -f film/script.md --voice-prompt "calm, warm narrator" --out film/vo.wav
    and gemini-api music "minimal pulse, 120 bpm, 20 seconds" --out film/
(4) @render uses Playwright to call seek(t) at 60 fps, then ffmpeg to mux frames + vo + music into film/out.mp4.
Verifier on a different model: duration 20.0s ±0.2s, every cut lands on a beat in the brief,
brand colors only from brief.md, audio peak below -1 dBFS. Reject with the scene number, not "make it better".
```

Prompt pack

Every prompt above plus the ones I keep in a snippets file. Placeholders in angle brackets.

- 1 · Orchestrator kickoff

First message in any new repo. Gets a map before anything is touched.

```python
Read AGENTS.md and the repo. Don't edit anything yet.
Give me: (1) a 10-line map of the codebase, (2) the 3 riskiest files and why, with paths and line numbers,
(3) which commands prove the project works. Then propose how you would split <goal> into 2-4 worker tracks
with owned paths, forbidden paths and a done condition for each.
```

- 2 · Read-only audit swarm

```python
/swarm Audit <N> areas of <repo> with separate read-only workers:
(1) <files> for <problem>, (2) <files> for <problem>, (3) <files> for <problem>.
Every finding needs a repo-relative path and 1-based line number.
Have a verifier on a different model cross-check every path and line, then post one ranked summary.
```

- 3 · Feature swarm with ownership

```python
/swarm Build <feature>. One worker per track:
@api owns <paths>, @ui owns <paths>, @tests owns <paths>. Nobody edits <shared files> without asking @coordinator.
Done = <test command> and <typecheck command> pass.
Verifier on a different model reads every diff and reruns both commands before accepting.
```

- 4 · Verifier system prompt

The body from Step 3, short version for any harness.

```python
You review, you never edit. Open every cited path. Re-run every command claimed to pass.
Reject any number without a command or file behind it. Reply "[accepted]" or "[rejected]" + numbered fixes
naming the file and line. Never write "looks good".
```

- 5 · Worker brief

```python
You are @<name>. You own: <paths>. You must not touch: <paths>.
Task: <one sentence>. Done when: <command> passes and <observable result>.
When finished, post "@verifier [done]" with: files changed, commands run with last 10 lines of output,
anything you could not verify marked "not measured". If blocked for more than 2 attempts, tag @coordinator.
```

- 6 · Deep debugging

For one stubborn bug, not a swarm. This is the shape of Theo's VPS hunt, where Neon traced 3.8s of a 6.3s worktree delay to a disk he had formatted for spinning drives and missed for three weeks.

```python
<symptom with exact numbers> happens on <machine>, not on <other machine>.
Measure before you theorize: time each stage, show me the table, then rank causes by measured share of the delay.
Check the boring layers too (disk format, mount options, DNS, CPU governor). No fix until the cause is measured.
```

- 7 · Landing page with Gemini media

The README's own example, works from any agent that read the AGENTS.md block in Step 6.

```python
Build a landing page for this app. Use Gemini to create a mascot image and a welcome voiceover,
and launch a managed research agent to investigate competing products.
Incorporate the assets and findings into the page.
```

- 8 · Motion film from a brief

```python
Write film/film.html: a <duration>s motion graphics film about <subject>, 1920x1080, 60 fps.
One file, Canvas + Three.js only, no external assets. Colors only from: <hex list>. Fonts: <font>.
Beats at: <0.0, 2.4, 4.8 ...> seconds; every cut lands on a beat.
Expose window.seek(t) that renders the exact frame at time t. Add a 2-line comment per scene with its time range.
```

- 9 · Read the result once

```python
Summarize this run for someone who saw none of it: what changed (files + one line each), what was verified
and how, what was rejected and why, what is still unverified, and the one thing I should check by hand.
Max 15 lines. No adjectives.
```

## What it really costs

Two ways to pay, and they behave very differently.

- **Subscription (Antigravity app, agy, T3 Code):** Google AI Pro is $19.99/month. The flat plan absorbs thinking tokens, which is why xhigh feels free there. It isn't: a swarm burns 4x to 5x the quota of one agent, and you can run out mid-run.
- **Gemini 4 Neon (API):** $3.00 in, $15.00 out per 1M tokens, cached input $0.15 (a 95% discount). Implicit caching kicks in on prompts of 4,096+ tokens, so keep your AGENTS.md and briefs at the top of the prompt and stable.
- **Gemini 4 Hydrogen (API):** $1.50 in, $7.50 out, cached $0.075. Your workers.
- **Gemini 4 Carbon (API):** intro price $2 / $10 through Nov 30, then $4 / $20 from Dec 1. If you prototyped on Carbon this month, re-check your bill next week.

![Figure 26](./images/figure-26.jpg)

Per-token price lies about per-answer price. Neon thinks a lot: on SimpleBench it averaged 2,385 output tokens per question against Opus 5.5's 575. So a full run cost $7.99 on Neon versus $2.74 on Opus 5.5, even though Neon's list price is lower.

![Figure 27](./images/figure-27.png)

What that means in practice: run Neon on High for planning and review where the tokens buy judgment, put the volume on Hydrogen, and save xhigh for the evening you're stuck.

That's the split Google's own number points at too: on High, Neon costs 32% less per task than Carbon.

Your first evening

1. **15 min:** install agy or the app, sign in, select Orchestrator · Neon High.
2. **10 min:** run prompt 1 on your main repo and read the map it gives back.
3. **25 min:** write AGENTS.md with commands, ownership and "done means", plus .agents/agents/verifier.md.
4. **30 min:** run a read-only /swarm audit with three tracks. Read only the final summary, then spot-check two findings by hand.
5. **15 min:** install gemini-api, paste the AGENTS.md block, ask your usual agent for a Deep Research report on a competitor.
6. **10 min:** pick one finding from the audit and run your first writing swarm on it, verifier on a different model.

Conclusion:

Prompting is now staffing

The difference between 12.8% and 39.0% on the same model was the harness. The difference between Theo's 7 days and his 10 hours was a team with a target. The difference between Flavio's summary and a confident wrong one was a verifier that checked line numbers.

Getting good with Neon used to mean writing a better prompt. This week it means writing a better org chart: who plans, who types, who checks, and what "done" means.

**Let Neon decide. Let Hydrogen type. Let a stranger check.**
