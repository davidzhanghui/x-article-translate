# GPT-6.3 Astra - how to get 101% of the best OpenAI model ( full prompting course)

- **Author:** Codez (@0xCodez)
- **Published:** 2026-12-11T19:11:38.000Z
- **Source:** https://x.com/0xCodez/status/2131667061084446925

![Cover](./images/cover.jpg)

---
GPT-6.3 Astra is the best model OpenAI has ever shipped, and 99% of people are prompting it like it's still GPT-6.2

- half pasted their old AGENTS.md, 400 lines of rules written for weaker models, and now wonder why Astra feels "careful"
- the other half type one vague line, flip Persistent mode on for everything and burn a week of limits by Sunday

OpenAI shipped it on December 11:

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

> Before the alpha, follow my Substack for more: [substack.com/@0xmovez](https://substack.com/@0xmovez)

If you think Astra is just "6.2 with better benchmarks", you're not alone. I thought the same for the first hour.

But 6.3 wasn't built to answer prompts better. It was built to take a goal, watch and listen to its own work, and keep going for up to 24 hours until the goal is met.

On Terminal-Bench 4.1 it scores 67.3% at $4.40 per task. Claude Fable 5.2 scores 65.8% at $49.98. Same job, about 11x cheaper.

And the people who got it a week early already moved their whole workflow. Matt Shumer burned 450 billion tokens testing it in one week. Another ripped 250,000 lines of code out of her repos in a single 12-hour run.

In this article, I'll show you exactly how:

- where to run Astra (Codex, ChatGPT Work, API) and which seat costs what
- the 3 lines in your AGENTS.md that are making 6.3 dumber, and how Astra deletes them itself
- how to write a prompt as outcome + verification instead of a list of steps
- Persistent mode: the ∞ button, /persistent, the 24h deadline in the API and when NOT to use it
- how to steer a run mid-flight from your phone without breaking it
- native audio and video: feeding it recordings and making it watch its own renders
- design, 3D and video prompts that produced the viral demos of launch day
- 10 copy-paste prompts, real costs and your first evening plan

One evening of setup. So bookmark this, you'll come back to it.

What Changed in GPT-6.3 Astra

Three things are new, and each one changes how you should write prompts. Everything else in this guide hangs on this picture.

![Figure 2](./images/figure-02.jpg)

- GPT-6.3 Astra (medium effort) - daily driver for hard work: multi-file bugs, design, docs, research
- GPT-6.3 Astra (Persistent ∞) - one goal, many attempts, up to 24h, checks itself against your criteria
- GPT-6.3 Astra (Ultra / subagents) - splits a big task into parallel agents, finishes faster
- GPT-6.2 Sol - OpenAI's own pick for everyday coding, the cheap lane
- You - write the outcome and the check, steer when something changes, judge the result

The short version of OpenAI's own guide: write less, verify more, let it run longer.

01. Setting Up GPT-6.3 Astra

![Figure 3](./images/figure-03.jpg)

> Option A · Codex app or CLI (subscription):

This is where the viral demos came from. Update first, the model only shows up on fresh builds.

```python
# CLI (Codex CLI 0.177.x shipped Dec 11)
npm install -g @openai/codex@latest
codex
/model        # pick gpt-6.3-astra

# Desktop app: update, then open the model picker under the composer
# If you see the Power slider, open Advanced and choose GPT-6.3 Astra
```

![Figure 4](./images/figure-04.jpg)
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

Plus, Pro and Business get 3x the Astra usage they had on 6.2. That's the main reason you can afford to make it your default now.

> Option B · ChatGPT Work (browser, desktop, mobile):

Same model, built for documents, slides, research and connected sources like Drive and Slack. Use it when the output is a file, not a diff.

> Option C · API (pay per token):

![Figure 5](./images/figure-05.png)

One number people miss: the API gives you a 1.05M token context, but Codex runs Astra with a 272,000 token default context. Huge monorepo dumps belong in the API or in a well-scoped Codex thread, not in one giant prompt.

> Which model for which job:

- bug that spans several services, a migration, design, video, research - GPT-6.3 Astra
- editing one file, drafting a report, everyday chores - GPT-6.2 Sol (OpenAI's own recommendation)
- fast writing, screenshots, computer use - GPT-6.1 Terra

Theo's take after one day says enough about where this lands:

![Figure 6](./images/figure-06.jpg)
*Theo - t3.gg
@theo
·
12月11日
GPT-6.3 Astra is, by far, the best model I have ever used. The only thing they did wrong here was name it GPT-6.3.

They should have called this GPT 7.

OpenAI just leaped from 3rd place back to 1st. This is my default model for almost everything now.
引用
OpenAI
@OpenAI
·
12月11日
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
729
883
1.5万*

Effort matters more than people think. OpenAI says that at medium effort, the setting most people actually use, 6.3 had the top scores and the lowest cost per task on its key benchmarks. Start there. Go high only when the task needs deep planning, and keep max for things you can't verify any other way.

02. Rewriting AGENTS.md for Astra

This is the step that pays off fastest, and it's the opposite of what most people do with a new model.

OpenAI's prompting guide for 6.3 opens with one instruction: start with your existing prompt and try removing broad rules about formatting, coding style and frontend design, one at a time.

Those rules were patches for weaker models. On 6.3 they do the reverse: they pin a smarter model to a worse default.

![Figure 7](./images/figure-07.jpg)

- cut first: "always end with a summary and next steps", "use bullet points", generic code style lectures, long frontend taste rules
- cut next: "stop and ask before every change" rules on tasks that have tests
- keep: architecture conventions, security boundaries, output formats your app parses, design tokens of an existing product

OpenAI's Eric Lim posted the same advice on launch night, plus one line people skip: start with medium effort.

![Figure 8](./images/figure-08.jpg)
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

> Make Astra audit its own rules:

Don't do this by hand. Point Astra at the official guide and let it review your setup. Vox posted the idea that went around on day one:

![Figure 9](./images/figure-09.jpg)
*Vox
@Voxyz_ai
·
12月11日
OpenAI's official guide to GPT-6.3 Astra is out. You can ask Astra to read it and update your prompts, rules and API calls for the new model.

Persistent mode: Astra keeps working on one task, questions its own assumptions and uses each attempt to improve the next, without
显示更多
引用
OpenAI
@OpenAI
·
12月11日
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
32
73
1,032*

> My version of that audit, tightened for Codex:

```python
Read https://developers.openai.com/api/docs/guides/latest-model
(section "Prompting best practices").

Then review AGENTS.md, every skill under .agents/ and any OpenAI API
calls in this repo against it.

Flag, with file and line:
1. Broad rules on formatting, code style or frontend design that the
   guide says to test-remove. Rank them by how much they constrain you.
2. Configs still using Pro mode or Ultrafast.
3. Rules that make you stop for confirmation on tasks that have tests.
4. Tasks with no way to verify the result.

For each: quote my line, quote the guide, propose the smallest diff.
List security and permission rules separately and do NOT touch them.
Show me the plan first. Change nothing yet.
```

> Fix the configs that will break:

Pro mode and Ultrafast are gone on 6.3. Old configs fail, they don't silently fall back.

```python
# In Codex: let the OpenAI Docs skill migrate the project
$openai-docs migrate this project to gpt-6.3-astra

# Responses API
model: "gpt-6.2-astra"  ->  "gpt-6.3-astra"
reasoning: {"mode": "pro"}  ->  remove "mode" (defaults to standard)
service_tier: "ultrafast"  ->  "fast" or omit

# Agents API, saved agent: set service_tier "fast" or "auto"
# in the SAME request as the model change, or the update fails
```

Then run your evals on the same tasks, one removed rule at a time. If quality holds, the rule stays deleted.

The "less rules" idea is also why this post exploded the night before launch. Gabriel's master prompt for fixing vibe-coded projects has 11K bookmarks, and its core line is that every hard rule costs the model IQ.

![Figure 10](./images/figure-10.jpg)
*gabriel
@gabriel1
·
12月9日
i told ai to go through every prompt i ever did, and put all prompt hacks into one master prompt

make your vibe coded v2 project from this prompt, and it should cut complexity by 10x and make the project much faster to work with
 文章
the master prompt (fix any vibecoded project)
before you do anything, read every single prompt i ever wrote about this project, the raw prompts and full transcripts, not summaries, with strong recency bias. then take 10 steps back and in an...
122
520
7,299*

Owen Gretzinger ran it on Astra and begged everyone to do the same:

![Figure 11](./images/figure-11.jpg)
*owen
@owengretzinger
·
12月12日
I'm BEGGING you to run this prompt on all your projects using GPT-6.3 Astra
引用
gabriel
@gabriel1
·
12月9日
i told ai to go through every prompt i ever did, and put all prompt hacks into one master prompt

make your vibe coded v2 project from this prompt, and it should cut complexity by 10x and make the project much faster to work with
 文章
the master prompt (fix any vibecoded project)
before you do anything, read every single prompt i ever wrote about this project, the raw prompts and full transcripts, not summaries, with strong recency bias. then take 10 steps back and in an...
44
137
3,491*

> Then add back the 3 lines that actually help:

Deleting is half the job. OpenAI's guide also quotes its own Codex system prompt, and three of those rules fix the most common agent failures:

caving under pushback, stalling at the first blocker, and going silent for an hour. Vox pulled them out overnight and the post took off:

![Figure 12](./images/figure-12.jpg)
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

```python
## Working style (AGENTS.md)
- When I push back, judge it on the merits. Defend your reasoning if
  it still holds, investigate if unsure, name the exact mistake if wrong.
- If your approach hits an obstacle, change approach inside the task
  scope and keep going. Stop only for my instructions, a policy, or a
  real technical dependency.
- On long runs, post a short progress update about every 60 seconds,
  at a natural break, then continue.
```

03. Prompting Astra with Outcomes

Astra is better at figuring out how. Your job moved to saying what, for whom, and how you'll know it's done.

![Figure 13](./images/figure-13.jpg)

> The shape that works:

```python
GOAL      Users on Safari can export the report as PDF again.
CONTEXT   Broke after the Dec 3 deploy. Repro: /reports/42 -> Export.
          Logs in @logs/safari-export.txt. Old working commit: a1f9c2e.
OUTPUT    A fix + regression test + 3-line note for the changelog.
BOUNDARY  Don't change the public API. Don't touch billing/.
VERIFY    Repro passes in Playwright WebKit. Full test suite green.
          If a blocker hits one part, finish the rest and tell me
          exactly what you couldn't do and why.
```

That last line is lifted from how OpenAI tunes its own Codex system prompt: finish the parts you can, explain the part you can't. Without it, Astra either stops early or quietly swaps in a different result.

> Describe the look and feel, let it pick the tools:

Pavel Rabtsevich burned 18B tokens as an early tester. His biggest change: he stopped naming tools and settings in his prompts.

![Figure 14](./images/figure-14.jpg)
*Pavel Rabtsevich
@p_rabtsevich
·
12月12日
回复 
@p_rabtsevich
i still write pretty long prompts, but Astra completely changed what i put in them. i used to specify every tool and setting

for web design, 3D and animation i get much better results when i describe how i want it to look and feel and let Astra pick the tools

3/5
2
3
13*

OpenAI says the same for animation: treat WebGL and Blender as examples, not requirements, and describe how the motion should feel. Their example is a character's foot that should stay planted until the next step.

> Tell it you're unsure:

Gegam's 6.2 guide (3.2K bookmarks) found something that works even better on 6.3. "Fix X" gets a literal patch.

"Something is wrong here and I don't know why, help me figure it out" gets real diagnosis.

![Figure 15](./images/figure-15.jpg)
*Gegam
@Gegam245074
·
12月7日
I was wrong about GPT-6.2 Astra. This model is really awesome. A guide to working with it properly

After Opus 5.5 got nerfed, I started looking for a replacement. I never got used to Gemini 4 Neon. It has a habit of not digging deep into the task during implementation and
显示更多
119
219
2,351*

> Let it push back:

6.3 is trained to defend its reasoning when you challenge it, if the evidence supports it. Give it permission explicitly, or it will cave to a bad suggestion to please you:

```python
If my suggestion conflicts with what you see in the code or data,
say so and explain why. If you're unsure, investigate before you
answer. If you were wrong, name the exact mistake and fix it.
```

Short prompts still work when the goal is clear. This FPS took 18 minutes from one line, all caps included:

![Figure 16](./images/figure-16.jpg)
*Rez
@RezAIT00
·
12月11日
GPT 6.3 Astra makes a FPS in 18mins, yes 18mins.... 

Prompt: "MAKE AN FPS, EVERYTHING ULTRA REALISTIC then make a beautiful trailer mp4" 

Are you actually kidding me right now? 

I have much much more to share, but I need to cool down before the x algorithm kills my account.
显示更多
69
141
1,428*

The lesson isn't "write short prompts". It's that a clear outcome beats a long procedure.

04. Running Persistent Mode

Persistent mode is the headline feature, and it's the easiest way to waste a week of limits.

It gives one request far more time than even max effort: Astra questions its own assumptions, tries again, checks against your criteria, and keeps going for hours. In the API the window is 24 hours.

![Figure 17](./images/figure-17.jpg)

> Turn it on:

- Desktop app: Settings › General › Persistent mode, then ∞ in the model picker
- Codex app, CLI or IDE: type /persistent or /goal, both start Persistent mode on supported models
- Not sure what "done" is yet? Start with /plan, let it interview you, then turn the plan into a goal

Eric Provencher from OpenAI's Codex team says read the docs before you try it:

![Figure 18](./images/figure-18.jpg)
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

Why the extra time is worth it:

![Figure 19](./images/figure-19.jpg)

On KernelGen 1P it went from 60.8% at max effort to 76.5% in Persistent mode. On hard open math problems, 67.3% to 78.5%.

And here's what that looks like on a real task. Same request, animate a proof about Navier–Stokes: about 25 minutes in Persistent mode vs 7 minutes in Ultra.

![Figure 20](./images/figure-20.png)

> The goal template from OpenAI's own docs:

```python
/goal Migrate this codebase from JavaScript to TypeScript.

Outcome:      Same behavior, every file in .ts, strict mode on.
Constraints:  No explicit `any`. Don't change public exports.
              Don't upgrade dependencies unless a type needs it.
Verification: tsc --strict passes with zero errors.
              Full test suite passes. Report the diff stats.

Send a short update when you finish each package or change
direction. If nothing changed, skip the update.
```

If the goal has no check, Astra can't tell good from good enough, and Persistent mode keeps going on your tokens.

OpenAI says it plainly: Persistent mode can use substantially more tokens, so you can hit limits sooner.

![Figure 21](./images/figure-21.jpg)

> What testers ran with it:

![Figure 22](./images/figure-22.jpg)
*Pietro Schirano
@skirano
·
12月11日
I can't describe how powerful Astra 6.3 is.
It's so good it might as well be called GPT-7.

It can conjure almost anything you want. It's an LLM, but also a world model with native audio and video understanding.

This was built in one prompt with persistence mode over 24 hours.
264
522
6,727*

![Figure 23](./images/figure-23.jpg)
*claire vo 🖤
@clairevo
·
12月11日
回复 
@clairevo
YES of course I also did *real* engineering, including ripping 250,000 lines of code out of my repos by letting gpt-6.3 + codex persistent mode run for 12 hours
4
79*

Notice the pattern. Each of these had something Astra could check by itself: the game plays, the code compiles, 1,200 test matches finish.

> What 30 minutes of Persistent buys you:

On launch night Jason (jxnlco, who works at OpenAI) asked people to drop prompts, and ran them in Codex with Astra in Persistent mode for 30 minutes each. The replies are the best free prompt library for 6.3 right now:

![Figure 24](./images/figure-24.jpg)
*jason
@jxnlco
·
12月11日
Drop a prompt below. I’ll run it in Codex with GPT-6.3 Astra in Persistent Mode for 30 minutes and share the results!
385
63
1,777*

The prompts that came back with something impressive all had the same shape: one concrete artifact, hard technical constraints, and a built-in test the result has to survive.

A single-file Three.js scene: a clockwork lighthouse on a stormy sea, Gerstner-wave ocean shader, the boat and buoy riding the same waves in JS, meshing brass gears, volumetric beam, day/storm sliders, bloom, no external assets.

Done in 28 minutes:

![Figure 25](./images/figure-25.jpg)
*jason
@jxnlco
·
12月11日
回复 
@humbljedi
28 minutes
2
4
168*

A real-time path tracer from scratch in WebGPU compute shaders, one HTML file, no libraries:

Cornell box, glass dragon, gold bunny, a prism casting a spectral rainbow, water caustics, fog, BVH built on the GPU, ReSTIR for 1,000 emissive tiles:

![Figure 26](./images/figure-26.jpg)
*jason
@jxnlco
·
12月11日
回复 
@karanganesan
2
1
64*

And an open one: "make a 3D simulation of this and make something new" pointed at a Cornell textile post.

Astra built a loom simulation plus a lamp design inspired by it, in 30 minutes:

![Figure 27](./images/figure-27.jpg)
*jason
@jxnlco
·
12月12日
回复 
@ChangJonathanC
GPT-6.3 Astra built Interlace, a 3D hybrid loom simulation, and Bloom, a textile lamp inspired by it, in 30 minutes. Video below.
2
1
25*

Notice what the weak prompts in that thread had in common: "solve this famous open problem, make no mistakes". No check Astra can run, no partial result that counts. Persistent can't fix a goal that has no finish line.

```python
[Persistent, 30 min budget]
Build <one artifact> as <single file / repo / printable parts>.
Hard constraints: <tech>, <no external assets>, <perf target>.
It counts as done only when <a test it must survive: sim passes,
60fps on a laptop GPU, every part prints without supports>.
Record a 20s capture of the result, watch it, fix what looks wrong.
If time runs out, ship the best working version + a list of gaps.
```

And the longest one-prompt run I've seen so far is from Dominik Kundel on OpenAI's DevX team: a 40-second sunset drive through a forest, rendered by a GPU renderer Astra wrote from scratch in C++ or Rust.

One prompt, Persistent, a 6-hour budget written right into the prompt:

![Figure 28](./images/figure-28.jpg)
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

Look at how little it says. The scene, the camera, the light, the look, the tool constraint ("create your own renderer"), and the time: "Work on this for 6h to get the best possible result you can achieve".

When the check is taste, put the time budget in the prompt and the model treats the full budget as its job.

05. Steering Long Runs

The old habit was: wait for the agent to finish, then correct it. With 6.3 that habit costs you hours.

Astra is built to take new input mid-task and fold it into the same run without forgetting the original goal.

> Steer vs queue in Codex:

- CLI: press Enter while it works to steer the current turn, Tab to queue for the next one
- Desktop app: Settings › General › Follow-up behavior sets the default
- Need a status recap? Ask in the same thread ("how much longer?") or open a side chat so you don't disturb the main run

![Figure 29](./images/figure-29.jpg)

Dominik Kundel directed OpenAI's own launch video this way, mostly from one Codex thread in Persistent mode. His breakdown is the best real-world manual for this feature so far:

![Figure 30](./images/figure-30.jpg)
*dominik kundel
@dkundel
·
12月12日
 文章
What it’s like to direct a launch video with GPT-6.3 Astra
Earlier this year I started exploring making little animations in Codex. I saw with every model a minor improvement. But the first few visuals I got out of GPT-6.3 Astra were magical. So I figured,...
38
259
1,365*

> What he actually did:

- first cut: Astra came back with 14 ideas in 18 minutes, then a 52-second cut with sound effects, about 30M tokens (40M with research)
- before bed: 5 messages in 8 minutes, ending with a deadline and permission to split work: "You can use subagents to divide and conquer. In total for all things you have 6.5h"
- 45 minutes later, from his phone: one more steer asking for an ImageGen reference for the robot arm scene
- 5.5 hours in: both cuts ready with every change, on time

> Steering prompt that keeps the run on track:

```python
Steer, don't restart: keep the original goal and all finished work.
New constraint: no team plays three away games in a row.
Re-check only the parts this affects, then continue where you were.
Deadline unchanged: everything ready for review by 07:00.
```

In the API, mid-turn steering goes over WebSockets with ws.response.steer(...). A steer doesn't extend the 24h deadline. To renew it, append a configuration_update item with the persistent setting again.

Gegam called this out back in his 6.2 guide: with Claude, a side question became the new main goal, while Astra kept its original one. His first impressions of 6.3 say it got even more diligent:

![Figure 31](./images/figure-31.jpg)
*Gegam
@Gegam245074
·
12月12日
GPT-6.3 Astra: First Impressions

1. 6.3 has become much, much more diligent. It understands intent really well, handles vague prompts perfectly, and completes almost any task on its own, flawlessly. It doesn't stop and it doesn't slack off. It works the way any good model should
显示更多
45
69
1,001*

06. Using Audio and Video Input

Until now models transcribed audio and sampled frames with tools. 6.3 takes sound and video in directly, as tokens.

That means two new prompt moves: send it real recordings as input, and ask it to check rendered output the way a human reviewer would.

> Audio in the API:

```python
response = client.responses.create(
    model="gpt-6.3-astra",
    input=[{"role": "user", "content": [
        {"type": "input_audio", "file_id": "file-abc123"},   # Files API, purpose=user_data
        {"type": "input_text", "text":
         "When did the customer first ask for a refund? Give mm:ss "
         "from the start of this clip and quote them. Mark speakers "
         "you're unsure about as unknown."},
    ]}],
)
```

- each recording up to 20 minutes, files up to 100 MiB (50 MiB inline)
- wav, mp3, m4a, webm, ogg and raw pcm (8–48 kHz)
- for an hour-long call: split into four 15-minute clips, run them in parallel, add each clip's start time to the timestamps
- asking several questions about one recording? keep instructions + audio identical and put the question last so prompt caching kicks in

> Video in the API:

```python
response = client.responses.create(
    model="gpt-6.3-astra",
    tools=[{"type": "video_read", "execution": "server"}],
    input=[{"role": "user", "content": [
        {"type": "input_video_reference", "execution": "server",
         "file_id": "file-xyz789"},
        {"type": "input_text", "text":
         "Listen for the presenter to say the price changed. Read the "
         "price on screen just before and after. Monthly or annual?"},
    ]}],
)
```

That prompt pattern is straight from OpenAI's docs and it's the key trick: use the audio to find the moment, then let Astra zoom into a few seconds at a higher frame rate instead of reading the whole video.

![Figure 32](./images/figure-32.jpg)

> Real things people did with it on day one:

![Figure 33](./images/figure-33.jpg)
*Michael Wall
@sound4movement
·
12月11日
 文章
gpt-6.3 astra for professional musicians
this model can hear. you can give it audio files and it can listen, perceive and understand the sound in so many new ways. set aside the idea of generating music in favor of the simple act of hearing...
84
294
2,054*

![Figure 34](./images/figure-34.jpg)
*jason
@jxnlco
·
12月12日
just how good is audio perception in astra 6.3 check out this drum solo
24
22
253*

And Thomas Ricouard from the Codex team used video and audio understanding to animate a Blender reconstruction of the Crystal Palace, checking its own animation as it went:

![Figure 35](./images/figure-35.jpg)
*Thomas Ricouard
@Dimillian
·
12月11日
Welcome to GPT-6.3 Astra! The first demo I want to show you is a reconstruction of the destroyed Crystal Palace in London. It's one of the most impressive Blender scenes I ever saw a model build and also a good demo for video and audio understanding for animations!
244
797
7,151*

Michael Wall's piece is the one to read if you work with sound. He fed Astra 500+ of his own tracks, had it flag labeling errors in his catalog and asked it to "translate" spoken words in a 20-year-old recording.

> Make it QA its own renders:

This is where most people leave quality on the table. Kundel's run caught a stutter only because Astra watched the piano demo: the hands moved at 24 fps inside a 60 fps video. Every frame looked fine, the motion didn't.

```python
After each render, watch the full clip with audio before you report.
Check: motion between frames (no jitter, no frame-rate mismatch),
contact points (feet planted, hands touching keys), audio in sync
with on-screen hits, text readable for 2+ seconds.
List what you found with timestamps, fix it, render again.
Only stop when a second full watch finds nothing.
```

07. Building Sites, 3D and Video

The most bookmarked launch posts weren't benchmarks. They were games, brands, circuit boards and films built in one thread.

OpenAI says reviewers preferred 6.3's sites over 6.2's in nearly four of five comparisons across 855 website prompts.

![Figure 36](./images/figure-36.jpg)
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

![Figure 37](./images/figure-37.jpg)
*Yahyavision
@yahyavision
·
12月11日
Just made this brand with one prompt with GPT-6.3 Astra
引用
OpenAI
@OpenAI
·
12月11日
2:09
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
43
39
1,319*

> The rule for design prompts:

Describe the audience, the product and the feeling. Give one real reference. Delete the 40-line "design rules" block you wrote for GPT-5.5, which is exactly the kind of broad frontend instruction OpenAI says to test-remove.

```python
Build the landing page for Tidepool, a tide-tracking app for
surfers in Portugal. Audience: locals who check conditions at 6am
on their phone. Feeling: calm, salty, a bit nerdy about data.
Reference: the attached photo of Nazaré at dawn.

Make the first screen the actual forecast, not marketing.
Generate real images, no stock-looking filler.
Before you finish, screenshot desktop and mobile with Playwright,
look at them, fix anything that overlaps or feels generic.
```

The most viewed demo of launch night (1.2M views) came from someone who trains these models at OpenAI.

Astra rebuilt the Sutro Baths, a San Francisco bathhouse that burned down in 1966, by first finding the historic building plans and hundreds of old photos. Research first, then Blender:

![Figure 38](./images/figure-38.jpg)
*Sharif Shameem
@sharifshameem
·
12月11日
6.3 Astra recreated the original Sutro Baths in Blender.

The bathhouse was destroyed in a fire in 1966 so there's almost no footage of it. But Astra found historic building plans and hundreds of old photos to create this historically accurate scene:
631
1,732
1.5万*

> 3D and games:

Astra writes Python for Blender and Three.js, generates its own assets and plays its own builds.

Matt Shumer's destruction game was a one-shot.

![Figure 39](./images/figure-39.jpg)
*Matt Shumer
@mattshumer_
·
12月11日
GPT-6.3 Astra one-shotted this jaw-dropping destruction game.

It's fucking unreal. Watch this video.

You have to try it: 
https://
spawn.co/@mattshumer/af
tershock
…
引用
Matt Shumer
@mattshumer_
·
12月11日
I called GPT-6.2 utterly unusable.

Then OpenAI sent me GPT-6.3 Astra.

I've spent a week testing it, and it absolutely blew my mind.

Watch my review: 
https://
youtube.com/watch?v=-pgxbO
jHsNA
…
1,030
2,150
1.7万*

Theo built a full browser game and spent hours playing it.

![Figure 40](./images/figure-40.jpg)
*Theo - t3.gg
@theo
·
12月11日
Fishslop was too easy for GPT-6.3 Astra. So I went further.

Introducing Slopwater, a genuinely good game I have spent hours playing. Available now in browser.

I still cannot fathom that this is real.
349
420
9,194*

Overnight the game demos got bigger. A war-torn city in a storm with zombie hordes: 80 meshes generated through Blender Python scripts, audio synthesized by the model, 9.86 MB in the browser.

50 minutes and, by the author's count, 2% of the $200 Pro quota:

![Figure 41](./images/figure-41.jpg)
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

**Amir Mushich** ran the same Blender prompt on 6.2 and 6.3 on an RTX 4070 laptop. 

6.3 nailed the hand angle that 6.2, Fable 5.2 and Gemini Neon missed, and after cache it used 8.6% fewer input tokens.

Rigging still felt better on 6.2, which is a useful reminder to compare outputs instead of trusting hype.

![Figure 42](./images/figure-42.jpg)
*AmirMušić
@AmirMushich
·
12月12日
GPT-6.3 Astra vs GPT-6.2 Astra / Blender test

I asked both models to build and animate this robotic hand on my RTX 4070 laptop. Same prompt, slightly different crops of the same image.

→ Modelling
6.3 understood the hand's angle properly (6.2, Fable 5.2 & Gemini Neon didn't
显示更多
26
17
227*

> Hardware and engineering:

Someone from the team that trained it showed a board laid out in about 6 hours in KiCAD 10, harness-free, mostly by writing files directly.

The launch post adds 3D-to-2D technical drawings and dense assemblies.

![Figure 43](./images/figure-43.jpg)
*PHBD
@0x50484244
·
12月12日
We've trained Astra to be state of the art at electrical and mechanical engineering. It is an incredible thought partner on complex hardware. Please use it to make the world more beautiful. 

(~6hr runtime, harness-free KiCAD 10; mostly direct file writing)
引用
OpenAI
@OpenAI
·
12月11日
2:09
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
106
268
3,734*

> Styles you can steal:

**Peter Gostev** published 630 reusable visual styles for C++ videos made with 6.3. Point your agent at the repo and pick a style by name instead of describing one.

![Figure 44](./images/figure-44.jpg)
*Peter Gostev
@petergostev
·
12月11日
I have created 630 re-usable styles for you to create C++ videos with GPT-6.3-Astra, explore the designs and point your agent to the repo

Site: 
https://
cpp-3d-styles.petergostev.chatgpt.site

Repo: 
https://
github.com/petergpt/cpp-3
d-styles
…
引用
Peter Gostev
@petergostev
·
12月11日
2:00
Movie I created with GPT-6.3-Astra by using C++  x.com/OpenAI/status/…
27
124
1,365*

```python
Clone https://github.com/petergpt/cpp-3d-styles and read the style
index. Make a 20-second C++ animation explaining how a CPU cache
works, in the style that fits a technical explainer best.
Tell me which style you picked and why, render it, watch it, fix it.
```

**Gabriel Chua from OpenAI** shared the one-shot prompt behind his "hello world" video. It's worth stealing for its shape: a role, an emotional target, hard limits, and complete freedom inside them:

![Figure 45](./images/figure-45.jpg)
*Gabriel Chua
@gabrielchua
·
12月12日
I asked GPT-6.3 Astra to say hello to the world. 

This video was created one-shot, prompt below 👇
40
74
937*

```python
You are GPT-6.3 Astra. Introduce yourself to the world in one
continuous, unbroken cinematic shot. Leave viewers awestruck by what
you can help them do and eager to start today.
Limits: no ImageGen, no skills, no past chats. No on-screen text
except "GPT-6.3 Astra" in the final frame.
You have full creative freedom and can use multiple agents. Surprise me.
```

(Paraphrased slightly; his exact wording is in the reply under his post.)

More from launch day worth opening: the flexible circuit demo, Keegan's 3-day build and a pelican that disappears when you pause the video.

![Figure 46](./images/figure-46.jpg)
*Keegan
@keegabit
·
12月11日
Built this using Astra 6.3 over the last 3 days

we are so back
引用
OpenAI
@OpenAI
·
12月11日
2:09
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
130
165
3,185*

![Figure 47](./images/figure-47.jpg)
*Chetaslua
@chetaslua
·
12月11日
GPT-6.3 Astra : natively understands audio and video now

> 3x usage vs GPT-6.2 Astra on Plus, Pro and Business

But let me show you what it can create in pure code 

this is my updated test of pelican riding bike when you stop video pelican disappear pure in code

play the video
显示更多
引用
OpenAI
@OpenAI
·
12月11日
2:09
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
22
18
386*

08. Building Agents with GPT-6.3 Astra

One Astra is good. Several Astras on different approaches, judged against the same criteria, is how testers got the best results.

![Figure 48](./images/figure-48.jpg)

> Can't decide between two ideas? Build both:

Pavel ran 617 subagents in one week. His best trick: when torn between two ideas, give each to a different agent and look at both versions side by side.

![Figure 49](./images/figure-49.jpg)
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

```python
I can't decide between a card layout and a dense table for the
orders page. Spin up two subagents, one per option, each in its own
worktree. Same data, same acceptance criteria: loads under 1s with
5,000 rows, works on a 390px phone, keyboard navigable.
When both are done, screenshot them side by side, score each
criterion, and recommend one. Don't merge anything.
```

Run parallel chats in separate worktrees, never on the same files. And on a laptop, turn on Prevent sleep while running.

> At scale:

Ben Davis had hundreds of 6.3 instances rendering 3D at once and had Astra build the load balancer for his home server too.

![Figure 50](./images/figure-50.jpg)
*Ben Davis
@davis7
·
12月11日
Thread of some of the many things I've been doing with GPT-6.3 Astra

You can do pretty much anything with this model, I have been having way too much fun with it

First, this is a very early concept for something much bigger I'm working on

1/7
292
703
6,316*

![Figure 51](./images/figure-51.jpg)
*Ben Davis
@davis7
·
12月11日
回复 
@davis7
A system that's been load balancing all of the machines on my home server so that I can actually get all of the 3D renders done while 100s of 6.3 instances are running 

7/7
16
10
536*

> Audit in the same thread, not in a fresh one:

Gegam's advice from the 6.2 days holds even more now: ask Astra to audit its own work directly, in the thread that has all the context. It finds product gaps, not just bugs.

```python
Audit what you just built as if you're the senior engineer who
has to own it in production. Rank the top 10 issues by impact:
bugs, missing states, security, performance, and product gaps
the spec never mentioned. For each, show evidence (file:line,
a failing command, or a screenshot). Then fix the top 3 and
prove each fix. Leave the rest as a list for me.
```

Claire Vo asked 6.3 which vendors her product could replace with in-house tools. About 6 hours later it had rebuilt $16K worth of dev tools and SaaS:

![Figure 52](./images/figure-52.jpg)
*claire vo 🖤
@clairevo
·
12月11日
回复 
@clairevo
I asked 6.3 astra what vendors I could rip out of 
@chatprd
 and replace with in-house solutions, and in ~6 hours it rebuilt $16k worth of dev tools + saas. i feel guilting saying which vendors, but... SaaS is dead again?
2
63*

Replit's team found the meta version: 6.3 is now writing the agent harness prompts in their continual learning pipeline.

![Figure 53](./images/figure-53.jpg)
*Michele Catasta
@pirroh
·
12月12日
Finally, a model that can prompt engineer itself.

GPT 6.3 Astra is out on 
@Replit
 , try it out.

3 ways we are using it at Replit →
22
41
273*

10 Prompts for GPT-6.3 Astra

Ten prompts that cover 90% of what I use Astra for. Each one has a goal, a boundary and a check.

> **1 · AGENTS.md audit**

Run once per repo, right after you switch to 6.3. Codex, medium effort.

```python
Read https://developers.openai.com/api/docs/guides/latest-model
(Prompting best practices). Review AGENTS.md and .agents/ against it.
Flag broad formatting, style and frontend rules to test-remove, Pro or
Ultrafast configs, confirmation rules on tested tasks, and tasks with
no way to verify. Quote both lines, propose the smallest diff.
List security rules separately and don't touch them. Plan first.
```

> **2 · Intent first**

For any messy project or vague ask. Inspired by gabriel1's master prompt.

```python
Before doing anything, read everything I've written about this
project, newest first. Tell me in 3 sentences what I'm actually
trying to achieve and who it's for. List what you'd question.
Then propose the simplest version that reaches that goal, and how
we'd prove it works. Wait for my OK.
```

> **3 · Outcome + verify (bug)**

```
GOAL: [what should be true when you're done]
CONTEXT: [repro steps, logs, last good commit]
BOUNDARY: [what must not change]
VERIFY: reproduce first, fix, re-run the repro, run the smallest
relevant test suite, report commands and results.
If a blocker hits one part, finish the rest and explain what's left.
```

> **4 · Persistent goal**

Codex, ∞ on. Only when the check is automatic.

```python
/goal [outcome in one sentence].
Constraints: [tools, boundaries, things to avoid].
Verification: [tests, metric, screenshot check] must pass.
Deadline: ready for review by [time]. Use subagents if it helps.
Update me when you finish a stage or change direction.
```

> **5 · Overnight batch**

```python
Here's all my feedback for tonight, in priority order:
1. [...]  2. [...]  3. [...]
You have [N] hours. Use subagents to divide the work.
Don't wait for me. When something needs my decision, make the
safest reversible choice, note it, and keep going.
Morning report: what changed, what you chose for me, what's left.
```

> **6 · Audio review**

```python
Listen to the attached recording. [Who is speaking, what it is.]
Give me: the 5 moments that matter most (mm:ss + quote), tone
shifts, background events, and anything a transcript would miss.
Mark unsure speakers as unknown. No summary paragraph.
```

> **7 · Video breakdown**

```python
Watch the attached video with sound. [What happens in it.]
Find [the moment / the mistake / the change] using the audio to
narrow the search, then inspect those seconds at a higher frame rate.
Answer with timestamps and what you saw frame by frame.
Then make a 30s explainer clip with arrows and a voiceover.
```

> **8 · Design brief**

```python
Build [product] for [audience] who [situation].
It should feel [3 words]. Reference: [one real image or site].
First screen = the real product, not marketing.
Before finishing: Playwright screenshots on desktop + 390px mobile,
look at them, fix overlaps and anything generic. Show me both.
```

> **9 · Two options side by side**

```python
Build [option A] and [option B] in two subagents, separate worktrees,
same data and acceptance criteria: [criteria].
Screenshot both side by side, score every criterion, recommend one.
Don't merge.
```

> **10 · Self-audit**

```python
Audit what you just built as the engineer who owns it in production.
Top 10 issues by impact with evidence (file:line, failing command,
screenshot). Include product gaps the spec missed.
Fix the top 3, prove each fix, list the rest for me.
```

Where Astra Still Breaks

Hype was loud overnight, so here's the most useful counterweight. Matt Shumer says he spent 450 billion tokens on Astra in one week, and his review is the most balanced one so far:

![Figure 54](./images/figure-54.jpg)
*Matt Shumer
@mattshumer_
·
12月12日
I spent 450 BILLION TOKENS testing GPT-6.3 Astra (in one week!)

Quick TLDR review:

The good:
- slightly smarter than Fable 5.2
- phenomenal software engineer
- best at 3D by miles
- best communicator I’ve ever used
- surprisingly fast on High thinking
- great design taste
- has
显示更多
My GPT-6.3 Astra Review
来自 somethingbig.ai
127
80
1,005*

- great: software engineering, 3D, communication, design taste, Persistent for long tasks
- weak: as a personal agent, it loses sight of goals, simplifies problems instead of solving them, and is lazy unless pushed
- his setup: Opus 5.5 managing 6.3 workers

Every one of those weaknesses is what the steps above fight: a written outcome keeps the goal in sight, a Verify line stops it from simplifying the problem away, and a self-audit pushes it past "good enough".

Your First Evening with Astra

1. Update Codex and switch to GPT-6.3 Astra at medium effort (5 min)
2. Run prompt 1 on your main repo, review the plan, apply the safe deletions (20 min)
3. Rewrite your next real task as Goal / Context / Output / Boundary / Verify and run it (30 min)
4. Drop one recording or screen video into Codex and ask prompt 6 or 7 (10 min)
5. Turn on Persistent mode in Settings › General, start one /goal with a test-based check (5 min)
6. Steer it once from your phone before bed, read the morning report (5 min)

Conclusion:

Prompting 6.3 is mostly deleting.

The rules you wrote for weaker models now hold Astra back, and the step lists you wrote to babysit them are the slowest way to use it.

What's left for you is small and hard: a clear outcome, a real check, and the judgment to say "that's not it" when it isn't.

Say what done looks like. Let Astra find the way. Make it watch its own work.

Covers (pick one; A is my pick)
