# GPT-6.3 Astra: how to build a realistic 3D Studio ( full prompting course)

- **Author:** Movez (@0xMovez)
- **Published:** 2026-12-11T19:11:38.000Z
- **Source:** https://x.com/0xMovez/status/2133949526553567667

---
GPT-6.3 Astra can model in Blender,  build worlds in Unreal Engine 5.9 on its own, but 99% of people are still prompting it like a landing-page builder

- half typed "make me a 3D game", got a grey box with a capsule character and went back to scrolling
- the other half saw the 13M-view Unreal clip and decided it had to be stock assets

OpenAI shipped the model on Dec 11:

![Figure 1](./images/figure-01.jpg)
*OpenAI
@OpenAI
·
12月11日
GPT-6.3 Astra can build things end to end that no model could before.

Including this video.

It sets the frontier across coding, visual design, and professional work—and is a better collaborator along the way.

Rolling out today, with 3x more usage for Plus, Pro, and Business vs
显示更多
3,780
1.6万
9.2万*

> Before the alpha, follow my Substack for more: [substack.com/@0xmovez](https://substack.com/@0xmovez)

If you think Astra makes 3D because it "knows Three.js", you're not alone. I thought the same.

But it wasn't built to type shader code. It was built to run a loop: build the scene, render frames, look at its own pixels, fix what looks fake, render again. For hours.

That loop is why one builder got a 9.99 MB playable city from two prompts in 1 hour 2 minutes using 3.6% of a $100 plan. Another shipped a game that hit 70,000 players after 68 prompts over 23 hours.

In this article, I'll show you exactly how:

- the full studio: Codex + Persistent mode, Blender 5.2 over MCP, Unreal Engine 5.9's new Unreal MCP, Three.js r187 with WebGPU, fal, Higgsfield and Tripo for assets
- how to run it as an agent team: one lead Astra, a subagent per engine, a critic model
- which engine to pick for which shot, based on 30+ real builds from the last 5 days
- the render-look-fix harness every good result on the timeline is quietly using
- how to write a brief like a location scout, plus the real prompts behind the viral scenes
- how to give Astra a clock, steer it mid-run and bring in a second model as a critic
- what it really costs, from 0.25% of a weekly limit to "almost all of it"
- the full build log of my game Highwater: 36 agent tasks, one night, a public site
- how to skip the engine and have Astra write the renderer in C++, from a 630-style library to a custom Metal ray tracer
- 12 copy-paste prompts

One evening of setup. So bookmark this, you'll come back to it.

## The map: one lead agent and its 3D team

A realistic 3D studio with Astra is not one app. It's four desks, and Astra sits at the first one and walks between the other three.

- GPT-6.3 Astra (Codex, Persistent ∞) - writes the scene, the scripts and the harness, renders test frames, critiques them, iterates
- Three.js r187 + WebGPU + TSL - real-time scenes that ship as one HTML file or a static site
- Blender 5.2 (bpy scripts, MCP) - heavy geometry, rigs, path-traced bakes and Cycles film renders
- Unreal Engine 5.9 (Unreal MCP) - open worlds, MetaHumans, Nanite, Lumen-class lighting
- fal, Tripo, Imagegen - reference images, textures, hero meshes, rigged characters, sound
- Gemini 4 Neon - brainstorms briefs and plays the build as a second pair of eyes

01. Install the studio - Codex, Blender MCP, Unreal MCP

Everything below is free or already in your plan, except Unreal's disk space and whatever you spend on fal or Tripo credits.

> Codex + Persistent mode:

Update the ChatGPT desktop app or the Codex CLI. Then go to Settings → General → Persistent mode. It adds an ∞ button next to the model picker.

Pick GPT-6.3 Astra, press ∞, and a single request can run for up to 24 hours. In the CLI, /persistent or /goal does the same.

> The local render kit (what Astra needs to see its own work):

```python
# macOS
brew install node ffmpeg uv
npx playwright install chromium

# Windows
winget install OpenJS.NodeJS Gyan.FFmpeg astral-sh.uv
npx playwright install chromium

# check
node -v && ffmpeg -version | head -1 && uv --version
```

Node runs the scene, Playwright gives Astra a headless Chromium with WebGPU to take screenshots, FFmpeg stitches frames into video. That's the whole "eyes" stack [@teddyaisi](https://x.com/@teddyaisi) uses for 4K scenes.

> Blender 5.2 LTS + MCP:

```python
# install Blender 5.2 LTS from blender.org, then:
codex mcp add blender -- uvx mcp-for-blender
uvx mcp-for-blender install-addon

# or the one-line setup that finds Codex for you
curl -LsSf https://www.mcp-for-blender.com/install.sh | sh
```

The add-on starts its server when Blender opens, and Codex gets tools like get_scene_info and execute_blender_code.

 Which runs Python in your live Blender. Save before long runs, or set BLENDER_MCP_SAFE_MODE=1 to block risky scripts.

> Unreal Engine 5.9 + Unreal MCP:

5.9 shipped Dec 10 with an Experimental Unreal MCP that launches with the editor. Setup is in step 08.

> fal (images, video, 3D, audio behind one sign-in):

```python
codex mcp add fal --url https://mcp.fal.ai/mcp-relay
codex mcp login fal
# or inside the Codex CLI: /plugins → fal
```

> Higgsfield (image, video and 3D models):

```python
codex mcp add higgsfield --url https://mcp.higgsfield.ai/mcp
codex mcp login higgsfield
# or: /plugins → Higgsfield (it's in OpenAI's plugin marketplace)
```

Higgsfield is one of the plugins in OpenAI's own marketplace (v1.2.1), and its MCP gives Astra a second asset desk next to fal

> Or skip the wiring: start from my Astra 3D Studio

I packed the methods behind my game into an open repo: [github.com/0xCodez/astra-3d-studio](https://github.com/0xCodez/astra-3d-studio), with a live demo at [site](https://0xcodez.github.io/astra-3d-studio.)

It's an agent-ready 3D workshop: brief a scene in one sentence, study light, materials and physics, then build and render it in Three.js, Blender or Unreal Engine.

Everything in it is made from code: geometry, procedural materials, light, motion and sound. No generated images, no downloaded art. It ships five studies, each runnable and documented:

- Meridian No. 7 field lens: optics and materials, Blender Cycles → GLB
- Vesper opal lamp: light, Three.js
- Valley Station bell: physics and sound, Three.js + Web Audio
- Meridian silk standards: cloth and motion, Three.js (the flags from the Highwater arena)
- Brass gallery: scene assembly, Unreal Engine 5 → GLB

```python
git clone https://github.com/0xCodez/astra-3d-studio.git
cd astra-3d-studio
npm ci
npm run doctor        # what it found: Node, Three.js, a capture browser, Blender, Unreal
npm run dev           # five studies: Final / Clay / Wireframe, Open in 3D
```

- Then turn an idea into a scene:

```python
npm run brief -- "A brass tide dial with a blue enamel face and a turning moon" --slug tide-dial
npm run dev           # open /work/tide-dial/
npm run render -- work/tide-dial --out ../tide-dial-proof
```

npm run brief writes work/tide-dial/BRIEF.md with a calibration gyroscope and a review checklist. It calls no model itself: you hand the brief to Codex, T3 Code, Claude Code or any coding agent.

Every Three.js scene is deterministic, so ?t=1.5 always gives the same frame and ?pass=clay or ?pass=wire switches the pass.

npm run render writes all three passes at the same time code. That is exactly the "eyes" step 03 is about, already built. Only Node is required; Blender and Unreal are optional.

> Skills worth installing on day one:

```python
# OpenAI's Game Studio plugin (Three.js, R3F, Rapier, glTF, playtest)
/plugins → Game Studio

# Amir Mušić's skills
git clone https://github.com/amirmushichge/anime-game-builder.git .agents/skills/anime-game-builder
# blender-cinematic-loops: unzip the release into .agents/skills/

# Meng To's character pipeline (Tripo → rig → three.js)
npx skills add https://github.com/MengTo/Skills --skill image-to-rigged-character
```

Call a skill by name inside the prompt, like Use $blender-cinematic-loops to…. Start a new session after installing, or Codex won't see it.

![Figure 2](./images/figure-02.jpg)
*AmirMušić
@AmirMushich
·
12月15日
GPT Astra 6.3 is your free motion designer now:


https://
github.com/amirmushichge/
blender-cinematic-loops
…
16
32
393*

02. Choose Three.js, Blender, Unreal or a custom engine per shot

Almost every viral build from launch week falls into one of five stacks. Pick wrong and you burn hours fighting the tool instead of the scene.

> Stack 1 · Pure Three.js, one HTML file:

Best for browser games and walkable scenes you want anyone to open. [@TokenGremlin](https://x.com/@TokenGremlin)'s racing city is 9.99 MB, [@Avenoxai](https://x.com/@Avenoxai)'s hoverboard game took 19 minutes, [@ish_creative](https://x.com/@ish_creative)'s photoreal pool walk is 124 KB.

![Figure 3](./images/figure-03.jpg)
*Token Gremlin
@TokenGremlin
·
12月13日
I gave GPT-6.3 Astra two prompts. The entire project took just 1 hour and 2 minutes, and I used only 3.6% of my $200 Pro plan quota.

First, I asked it to build an open-world racing game inspired by Forza Horizon. Then I asked it to transform the world into a dystopian cyberpunk
显示更多
475
712
8,167*

His first launch-day build was 1 hour 11 minutes for a whole world in one HTML file under 15 MB, no external assets. That one did 10K likes.

![Figure 4](./images/figure-04.jpg)
*Token Gremlin
@TokenGremlin
·
12月12日
GPT-6.3 Astra solved game development.

I built this in just 1 hour and 11 minutes. An entire 3D world, running straight in the browser, inside a single HTML file under 15 MB. No external assets.

At this point, the only limit is my creativity.

Link to play below.
730
1,068
1.1万*

And it's not just toys. [@norio](https://x.com/@norio)'s Tokyo street is live at [norio.github.io/tokyo-platform](https://norio.github.io/tokyo-platform/), and [@diegocabezas01](https://x.com/@diegocabezas01) made a fighter-jet takeoff in Three.js on Persistent mode where the engine sound drives the camera shake.

![Figure 5](./images/figure-05.jpg)
*norio
@norio
·
12月12日
翻译自 日语
显示原文
已经做成可以在浏览器里实际运行的版本了。

https://
norio.github.io/tokyo-platform/

优化得还不够，所以可能需要一定的机器配置。
#threejs
引用
norio
@norio
·
12月12日
翻译自 日语
GPT-6.3 Astra (max) 不到40分钟就做出来的东西……刚才晚饭前先给了初步指示，吃完饭一看，一次就出了这个。还体贴地准备了视频。太厉害了，简直让人害怕。

不过，招牌的朝向有点怪，而且照例还是有Z-fighting，但这么大的体量和细节，居然能在40分钟左右从零做出来，也太离谱了吧 #threejs
40
559
4,859*

> Stack 2 · Three.js as plumbing, a custom engine on top:

This is where the "is that real?" scenes come from. [@Dimillian](https://x.com/@Dimillian)'s Afterlight uses Three.js only for camera and GPU buffers, then C++ for multi-bounce GI, GLSL for materials, custom HDR and volumetrics.

![Figure 6](./images/figure-06.jpg)
*Thomas Ricouard
@Dimillian
·
12月12日
Here is probably the most impressive demo you can experience right in your browser, built with GPT-6.3 Astra. My initial goal was to make it implement a cleanroom version of global illumination, but we went much further. Welcome to Afterlight! 

…
https://afterlight-
piscine-des-ormes.openai.chatgpt.site
453
1,387
1.2万*

[@ish_creative](https://x.com/@ish_creative) noticed the same pattern: once Astra leans on C++, quality jumps, and the walkable photoreal scene still ships as 124 KB of HTML.

[@pradeepXkapoor](https://x.com/@pradeepXkapoor) skipped the browser entirely: C# and Direct3D shaders, a dragon-riding game at about 54 fps at 1080p on Windows.

![Figure 7](./images/figure-07.jpg)
*Pradeep Kapoor
@pradeepXkapoor
·
12月15日
I wanted to create a simple demo game for windows, experimenting with graphics and how far I can push it. 

I used GPT Astra 6.3 to build a dragon riding game, it only works on windows as it used C# and Direct3D shaders, running at about 54 fps at 1080p

Adding github link in
显示更多
72
76
1,040*

> Stack 3 · Blender, rendered as film:

When you need a shot, not a game. [@mizugame_22](https://x.com/@mizugame_22) rebuilt Kowloon Walled City 1987 in Cycles: 50 seconds, 14 cuts, 102 people, all made by script

> Stack 4 · Unreal Engine 5.9:

Open worlds with real characters. [@xikhar](https://x.com/@xikhar) (12 hours), [@kevin_t_ngo](https://x.com/@kevin_t_ngo) (18 hours) and [@echtzeittokyo](https://x.com/@echtzeittokyo) (about 4 days) all mixed Unreal, Blender and generated assets.

> Stack 5 · An engine built for agents:

[@SeanPinnock](https://x.com/@SeanPinnock) launched Talos, a Rust engine with deterministic simulation and sub-second launches. His head-to-head claim.

Agents finish the same tasks 2–3× faster on half to a third of the tokens.

![Figure 8](./images/figure-08.jpg)
*Sean Pinnock
@SeanPinnock
·
12月15日
Today I'm excited to announce the launch of the Talos Engine.

A game engine built in Rust specifically for vibe coding games.

I started building this engine because, as amazing as AI is, I kept wondering why it took so long to vibe code games in Unreal when I could vibe code a
显示更多
812
1,604
1.8万*

Rule of thumb: start in Three.js. Move to Blender when geometry gets heavy, and to Unreal when you need humans that move like humans.

03. Build the render → screenshot → fix loop with Playwright and FFmpeg

Astra can only fix what it can see. Every great result on the timeline has the same hidden first step: a harness that renders frames, saves them, and lets the model judge them.

[@teddyaisi](https://x.com/@teddyaisi) put it simply: when the whole world lives in text files, Astra gets the full loop without anyone touching a mouse.

> The trick that makes it work: one clock

Drive every wave, car and camera move from one deterministic time value t. Then headless Chromium can step t frame by frame, take stills at fixed moments and export 4K offline with real motion blur, no matter how slow your laptop is.

It also means a "fix" can be checked: same t, same frame, before and after.

```python
Before building any scene, set up the render harness in this folder.

1. A dev server with a local link I can open.
2. A headless snapshot command (Playwright, Chromium with WebGPU) that
   captures 6 stills at fixed times t = 0, 5, 12, 20, 30, 40s and saves
   them to /proof/<pass-number>/.
3. Every moving thing reads from one deterministic time value t.
   Same t must give the same frame.
4. An offline 4K export: step t frame by frame, accumulate several
   samples per frame for motion blur, mux audio with FFmpeg.
5. Keep the last good pass. If a pass looks worse, roll back.

Run it once on a test cube, show me the 6 stills and the export command.
```

> Record inputs, replay the exact shot:

For games, lock the camera path and record inputs. [@max7dev](https://x.com/@max7dev)'s tip: you change a light, replay the same take, compare. His prompt is in the pack below.

[@Avenoxai](https://x.com/@Avenoxai)'s [subway-game](https://github.com/avenoxai/subway-game) repo shows the grown-up version: a 120 Hz simulation, npm test checks deterministic playback and 41 release timings.

> Same idea for motion design:

Python draws each frame, a small C++ renderer shades the studio, FFmpeg exports 1080p. python [film.py](https://film.py/) --preview 36 201 326 442 565 710 renders only those frames, so the agent checks six stills instead of a whole film.

04. Write the scene brief and split it across 7 subagents

The biggest mistake in long 3D prompts: prescribing the tech. "Use a bloom pass and planar reflections" boxes Astra into your assumptions.

Describe the place in the words an architect, cinematographer or botanist would use. Let Astra pick the math.

> A real brief, [@teddyaisi](https://x.com/@teddyaisi)'s forest cathedral:

```python
Build a 60-second 4K cinematic walkthrough of a colossal European Gothic
cathedral abandoned for over a century deep inside an old-growth temperate
forest, as a complete, believable 3D world filmable from any camera angle.
Research medieval Gothic structural mechanics, stone carving craft,
stained-glass leading, temperate forest plant succession, and architectural
weathering patterns first. Reconstruct 40-meter ribbed vaults, carved Gothic
piers, partially collapsed roof bays, and a massive ancient oak bursting out
of the central nave floor as nature reclaims the building.

Leave dense physical evidence of time: shattered stained glass, thick roots
splitting floor tiles and wrapping stone shafts, erosion, moss and lichen on
limestone, collapsed pews, rusted iron, and puddles mirroring the vaults
above. Focus on volumetric light shafts, colored light through glass onto
damp stone, drifting pollen, wind in the vines, and physical reflection,
refraction, and subsurface scattering.

Everything must exist in true 3D space with no single-camera forced
perspective or flat 2D cutouts. Use sub-agents to research, build, render,
and harshly critique each pass across architecture, botany, weathering
patina, lighting, and cinematography until every CG giveaway is gone.
```

Not one Blender node name or polygon budget. Astra started by writing itself notes on Gothic load paths before placing a single stone.

Teddy
@teddyaisi
·
12月14日
 文章
How to Make Realistic 3D Scenes with GPT-6.3 Astra (A Crash Course)
Over the past three days with GPT-6.3 Astra, I built four 4K 3D scenes entirely from code: a rainy sixth-floor catwalk behind a Kowloon neon sign, a misty late afternoon on a Bangkok canal, 100,000...
17
101
1,073

> [@norio](https://x.com/@norio)'s structure, translated from Japanese:

His prompts get 30–40 minute one-shots on Astra (max). Four labeled blocks: setting, lighting and atmosphere, camera and experience, workflow and quality bar.

```python
Using Three.js, build the most photorealistic, striking 3D scene possible
that runs in real time in the browser, with HDR global illumination
(indirect and bounce light). Full code.

[SETTING] A narrow residential lane in Japan just after rain. Old two-storey
houses with tile roofs, mortar and board walls, block fences, house-number
plates, potted plants, AC units, gutters, U-shaped drains. Concrete poles
and tangled overhead wires. A car with headlights on at the far curve.
Cracked asphalt, rain streaks on walls, moss on fences. Stress the contrast
between mirror-like puddles and matte drying surfaces.

[LIGHT] Magic hour after rain, golden to blue. Sunlit cumulus in orange,
pink and violet. Cool sky light vs warm streetlamps and windows, all
stretched across the wet road.

[CAMERA] First-person walk like a body camera: eye height, subtle head bob,
wide-angle perspective, auto exposure, slight lens distortion, film grain.

[WORKFLOW]
- Fetch the reference images you need and use visual understanding tools.
- Don't stop at code. Launch the scene, walk it, screenshot several angles,
  and fix scale errors, blown or crushed lighting, floating objects and
  anything that looks CG. Iterate until it matches the references.
- Use as many sub-agents as you like: renderer + HDR/GI + sky shaders;
  houses, road and drains; poles, wires, lamps, props, car; original
  textures and roughness maps for wet asphalt and weathered walls.
```

[@norio](https://x.com/@norio) used the same brief shape with a reference photo for the Kamakura railway crossing: GPT-6.3 Astra on max, 38 minutes.

![Figure 9](./images/figure-09.jpg)
*norio
@norio
·
12月14日
翻译自 日语
显示原文
GPT-6.3 Astra (max) 38分钟

> 提示词（本次还使用了参考照片）：

请使用最新版 Three.js，采用支持 HDR 的全局光照（间接光、反弹光），以完整代码在浏览器中实现一个尽可能逼真、令人印象深刻、可实时运行的 3D 场景。请同时参考所附照片。

【场景与主题】
显示更多
35
226
1,944*

> Read the last block of that brief again. It's an org chart.

"Use as many sub-agents as you like" plus a list of layers is how you turn one Astra into a team. The lead splits the scene, each subagent owns one layer, and nobody touches another agent's file.

[@Dimillian](https://x.com/@Dimillian)'s Afterlight run ended with 7 agents finished.

> How my own team is split:

In my Astra 3D Studio the split is by file, so parallel agents never edit the same thing. docs/brief.md gives every scene six owners:

- Lead: BRIEF.md, main.js, stage.js. Integrates the model, keeps camera, framing and capture working
- Model: geometry.js. One group, metres, +Y up, +Z front, table at y = 0
- Finish: materials.js. Material names agreed with the model owner before anyone starts
- Light: lighting.js. Returns the camera target, eye and field of view
- Motion: motion.js. pose(subject, seconds) gives the same transforms after a seek, a replay or a fresh load
- Review: qa.js, QA.md. Measures the object and inspects actual frames before sign-off

The handoff line I give the lead: "Agree on dimensions, material slots and pivot names before splitting the work. Check three passes and a narrow phone view. Record evidence in QA.md."

I run that team in T3 Code. Step 09 shows the whole log of a game built that way.

```python
You are the lead. Don't build anything yourself in the first 10 minutes.
Split [scene] into subagents, one per layer: renderer + light, architecture,
props, textures, camera. Add one QA agent that only walks the scene and
writes issues to /proof/qa.md, never fixes. Each subagent owns its own
files and must hand back a still from /proof/, not just code. Merge every
30 minutes, render the same five angles, and route fixes to the owner.
```

05. Set a 3-hour clock in Persistent mode and steer with director notes

Astra is the first model that paces itself to the time you give it. Tibo, who runs Codex at OpenAI, said it on launch day.

Tibo
@thsottiaux
·
12月12日
GPT-6.3 Astra answers well to time-based constraints. 

Try telling it "Quick, I need this in 2 mins" or "You can take 20 mins on this, no problem it's not urgent and I prefer it to be very polished".
1,360
1,366
2.4万

Put the time budget in the last line of the brief. [@teddyaisi](https://x.com/@teddyaisi)'s Kowloon catwalk ended with:

```python
Critique every pass harshly for anything that gives away CG, and keep
improving until it looks filmed on a modern cinema camera. Deliver the
final 4K video in 3 hours, and push visual quality as high as you possibly
can inside that window.
```

With 3 hours it ran six full critique rounds before the final render. With 5 hours on the Bangkok canal it ran nearly twenty.

Longer clocks buy detail you can see. [@EHuanglu](https://x.com/@EHuanglu)'s anime village took 7 hours, and [@LexnLin](https://x.com/@LexnLin)'s close-ups show the payoff: the small stuff holds up when the camera gets close.

![Figure 10](./images/figure-10.jpg)
*el.cine
@EHuanglu
·
12月13日
Astra 6.3 built entire Naruto village in 7 hours
 由 AI 生成
342
931
1万*

![Figure 11](./images/figure-11.jpg)
*Leon Lin
@LexnLin
·
12月12日
GPT-Astra 6.3 is INSANE at 3D, just look at the details
106
206
3,361*

> What a real 3-hour Persistent run looks like:

> Check in twice, not constantly:

- 15–20 minutes in: open the local link, check the blockout framing before shaders get heavy
- right before the final export: scrub close-up stills at 4K

Plain director notes beat technical instructions. These are real steers from [@Dimillian](https://x.com/@Dimillian) and [@teddyaisi](https://x.com/@teddyaisi):

```python
Keep the camera and exposure fixed. Change the sunlit floor from blue to
red and recompute the bounced light. Show me the shaded wall with the floor
out of frame.

Can we make it feel more visceral, like I'm actually wearing a body cam?
Give the lens a slight curve at the edges, with slightly colder, more
exaggerated colors.

Run one more pass. The stone columns still aren't good enough and the
material feels fake. Do a dedicated refinement pass targeting every stone
pier in the cathedral.
```

Thomas Ricouard
@Dimillian
·
12月13日
Here is how I get started with GPT-6.3 Astra on photorealism projects in a custom engine 🧵
35
67
1,155

[@n1stal](https://x.com/@n1stal)'s warning after his launch-video remake: be vague and super ambitious, but ask for frequent updates, because Astra can go a long way in a direction you don't like.

> Add a second model as the critic:

[@oguzsai](https://x.com/@oguzsai) built a 3D endless runner in just over 3 hours: 5 iterations, 18 mechanics. Gemini played the build and spotted issues, Astra fixed them.

![Figure 12](./images/figure-12.jpg)
*Oguz 🪼
@oguzsai
·
12月14日
From an idea to a playable 3D endless runner in just over 3 hours. 🐙

Built with Astra 6.3 and Three.js.

5 iterations. 18 mechanics.

Gemini reviewed the gameplay. 18 minutes of final polish.

All in a single HTML file.

#AI #GameDev #VibeCoding #ThreeJS #Astra63 #Astra
126
141
1,428*

```python
(Gemini 4 Neon, attach a screen recording of the build)
You are a harsh playtester and cinematographer. Watch this 60-second
capture. List the 10 things that most break the illusion, in order of how
much they hurt. For each: timestamp, what you see, what a real camera or
real place would show instead. No code, no shader names.
```

Paste the list back into the running Astra thread as a steer. Honest limit: [@earthtojake](https://x.com/@earthtojake)'s swing game was "not one shot". 68 prompts over 23 hours, and they started from scratch twice.

![Figure 13](./images/figure-13.jpg)
*Jake Fitzgerald
@earthtojake
·
12月13日
Spiderman was my fav game as a kid, swinging through the streets of New York was so addictive

I also love the 2.5D painterly animation style of the new "Into the Spiderverse" movies

So I asked Astra 6.3 to cook up a spiderman game in the style of those movies

And it's awesome
409
516
5,665*

06. Build scenes in Blender 5.2 with Python scripts over MCP

Astra doesn't drag vertices. It writes Python that builds the scene, renders it, looks at the render and edits the script.

That's why Blender scales so well: a whole district is a file Astra can rerun.

> What it looks like at scale:

[@dhruvalgolakiya](https://x.com/@dhruvalgolakiya) got a V1 of a whole cliffside scene in 2 hours with Astra, Blender and fal: clay first, then light and clouds.

![Figure 14](./images/figure-14.jpg)
*Dhruval
@dhruvalgolakiya
·
12月13日
Astra 6.3 + Blender + 
@fal
 is getting pretty good

V1 of this entire scene with astra 6.3 in 2 hours
30
50
731*

> The Blender prompt I'd start with:

```python
Use the Blender MCP. Build [scene] as Python scripts in /blender/,
one script per layer: terrain, architecture, props, people, lights, camera.
Every script must be re-runnable from an empty file.

After each layer, render three views at 960px in Eevee: wide, eye-level,
close-up. Save them to /proof/. Show me clay (no materials) before you
texture anything, then wireframe + clay + final for the same frame.

Scale is real meters. Nothing floats, nothing intersects. When the look is
locked, export hero assets as GLB for Three.js and render the film pass in
Cycles. You have 4 hours in Persistent mode. Send me the clay stills first.
```

> For finished loops and reveals:

Amir's [blender-cinematic-loops](https://github.com/amirmushichge/blender-cinematic-loops) skill directs one shot in Blender 5.2: low-res motion test first, render 73 frames, compare first and last, export 72 for a seamless loop, then a wireframe reveal.

```python
Use $blender-cinematic-loops to make a six-second vertical loop at 24 fps.
A chrome beetle unfolds its wings on a spinning vinyl record. Follow the
needle at groove level, rise with the beetle and return to the opening
reflection. Show me a low-resolution motion test before the final render.
Deliver the editable Blender scene, clean MP4 and a wireframe reveal.
```

Heavy Cycles renders choke a laptop. [@earthtojake](https://x.com/@earthtojake) rents GPUs on demand through [renderboy.dev](https://renderboy.dev/) for that part.

07. Generate characters, props and VFX with fal, Higgsfield and Tripo

Pure code gets you architecture, water and light. It struggles with faces, cloth and organic hero props.

So the best builders let Astra call other models through MCP and treat them like suppliers.

> [@xikhar](https://x.com/@xikhar)'s checklist for game prototyping with agents:

- images for reference and textures
- video for reference and animation guidance
- 3D generation for very complex, detailed assets
- audio models for music and sound effects

He runs all of it through fal with one key or MCP. On his GTA-style test he spent a bit over $150 on fal, partly on video-to-animation experiments. Characters in the clip below came from Tripo, the rest is Blender.

![Figure 15](./images/figure-15.jpg)
*Shikhar
@xikhar
·
12月12日
GPT 6.3 Astra. 12 hours of work.

Unreal × fal × Blender

Something ends. Something begins.

Early preview:
1,674
4,031
4.4万*

> Characters: Tripo, rigged in one pass:

[@MengTo](https://x.com/@MengTo) let Astra run 30 hours in Persistent mode on an Elden Ring theme park, with characters generated and rigged through Tripo's MCP and the H3.5 model.

![Figure 16](./images/figure-16.jpg)
*Meng To
@MengTo
·
12月14日
It's insane what Astra 6.3 can do with Blender in 30 hours in persistent mode.

I asked for an Elden Ring theme park and it generated all the characters, 3d scenes and even rigged them using Tripo3D.
94
105
1,211*

His open skill writes the route down: H3.5 for the closest look, Smart Mesh P2.0 for clean quads, rig as Humanoid with a 65-bone Mixamo skeleton (20 credits), export GLB with "Animation stay in Place", preview in Three.js. It asks you to approve every paid step.

> One asset, four tools, start to finish:

[@kevin_t_ngo](https://x.com/@kevin_t_ngo)'s breakdown of Signal Nine is the clearest look at the asset desk working: the plane started as a fal image, became a 168,518-triangle

3D study with Tripo H3.5, got rebuilt in Blender as 26 mesh objects, then flew in Unreal 5.9 on a camera path scripted with Codex.

> Props from a picture:

[@echtzeittokyo](https://x.com/@echtzeittokyo)'s Blade Runner apartment: Astra counted the wall tiles, solved the film cameras and modeled through MCP in Blender. Props went Seedream → Tripo. Everything runs in Unreal 5.9.

> Or let Higgsfield do the 3D step:

If you installed Higgsfield in step 01, the same "picture → mesh" hop is one tool call.

Astra sends a reference to generate_3d, or blocks out a set in Scene Builder 3D, pulls the .blend into your local Blender and keeps building on it.

```python
Use the Higgsfield MCP as the asset agent. For each prop in /refs/props/:
generate a clean product-style reference image first, then generate_3d from
it. Reject any mesh with melted details, open holes or baked-in lighting
and retry once with a cleaner reference. Download the GLB, place it in
Blender at real scale, render clay + final at 960px and add both stills to
/proof/assets/. Stop and ask me before spending more than [N] credits.
```

> VFX from a 4-second clip:

Amir generated an explosion on pure black with LTX-2.5 (about $1 for two takes), had an agent cut it into a sprite sheet and drove a real light from each frame's brightness. His video prompt:

08. Build an open world in Unreal Engine 5.9 with Unreal MCP

Unreal 5.9 landed Dec 10, the day before Astra, and it's built for agents. Unreal MCP launches with the editor and keeps sessions connected across restarts.

> Connect Codex:

1. Edit → Plugins: enable Unreal MCP (on by default) and All Toolsets, restart
2. Edit → Editor Preferences → Agentic Workflows → Model Context Protocol: Auto Start Server is on, port 8000, path /mcp
3. Under MCP Client pick Codex and press Generate Client Config, or run the console command below
4. Start Codex from the project folder and ask "What actors do I have selected?"

```python
# Unreal console
ModelContextProtocol.GenerateClientConfig Codex
# writes [mcp_servers.unreal-mcp] to .codex/config.toml (write-once)

# or add it by hand from your terminal
codex mcp add unreal-mcp --url http://127.0.0.1:8000/mcp
```

The toolsets cover actors, Blueprints, materials, MetaSounds, PCG, Niagara, Sequencer, profiling and automation tests, and Astra sees viewport screenshots.

Limits: Experimental, loopback only with no auth, and tool calls run one at a time on the game thread.

> What the Unreal builds have in common:

- [@xikhar](https://x.com/@xikhar): MetaHuman + GASP for walking and running, every other animation custom, no external 3D assets in his GTA-style test
- [@kevin_t_ngo](https://x.com/@kevin_t_ngo): 18 hours, Astra + Unreal + Blender + fal, the rain scene took longest because drops had to soak into the glove fabric
- [@echtzeittokyo](https://x.com/@echtzeittokyo): about 4 full days, smooth on a 4090, almost all of a $200 plan's weekly limit

![Figure 17](./images/figure-17.jpg)
*echtzeittokyo エヒトツァイト
@echtzeittokyo
·
12月15日
Breakdown: rebuilding Deckard's apartment from Blade Runner, tile by tile.

Astra 6.3 counted the blocks, solved the film cameras and modeled through MCP in Blender. Props via Seedream → 
@tripoai
.

All real-time in 
@UnrealEngine
 5.9
246
896
5,851*

![Figure 18](./images/figure-18.jpg)
*Kevin Ngo
@kevin_t_ngo
·
12月13日
GPT 6.3 Astra + Unreal + Blender + fal, made in 18 hours
749
1,113
1万*

[@xikhar](https://x.com/@xikhar)'s own take after his second Unreal test: he "lazy-prompted" it on a $200 plan plus fal and Unreal, with no external 3D assets.

![Figure 19](./images/figure-19.jpg)
*Shikhar
@xikhar
·
12月15日
6.3 Astra has raised the floor for game dev.

Daniel isn't wrong. In a few months, with enough tokens and hardware, you could get pretty close to GTA 6 in terms of graphics and gameplay.

I lazy-prompted this on a $200 plan + fal + Unreal Engine. No external 3D assets.
引用
Daniel Vogel
@EpicVogel
·
12月13日
回复 @TLoCam 和 @marlonmisra
GTA is a masterpiece of decomposable features, but none of them are out of reach of AI.

On the current exponential curve, the mechanical aspects of building the game (world scale, content, interactions, systems) will be straightforward and fast in that timeframe. 

I’m leaving a
78
64
823*

> Unreal without opening the editor: the brass gallery

The Unreal study in my Astra 3D Studio is small on purpose: a one-metre brass clock under a stone arch, three movable rect lights and a 30 mm Cine Camera, all from Unreal's built-in cube, cylinder and sphere.

What matters is how it's built. A Python bridge plans the whole map without Unreal, then builds it in a fresh content-only project through an editor commandlet:

```python
python3 -B adapters/unreal/bridge.py plan --full   # every actor and finish, read-only
python3 -B adapters/unreal/bridge.py discover      # finds your editor, no launch
python3 -B adapters/unreal/bridge.py build --out "$(mktemp -d)/map" --run --glb
```

> The Unreal kickoff:

```python
You're connected to my Unreal 5.9 editor through unreal-mcp, Blender
through blender MCP and fal. Build [place, time, one event] as a playable
level.

Blockout first with simple meshes, then take viewport screenshots from
the player start, a high wide and a close-up. Wait for my notes.
Hero props: generate reference with fal, mesh with Tripo, clean in Blender,
import as Nanite. Characters: MetaHuman with GASP locomotion.
Use PCG for scatter, Sequencer for a 30-second flythrough.
After every pass: screenshots + stat unit numbers. You have 6 hours.
```

One honest gap: 5.9's web export is Experimental, needs a source build and uses the mobile renderer. For the browser, Three.js is still the shorter road.

09. Skip the engine: write the renderer in C++ with Astra

Steps 06 to 09 lean on Blender and Unreal. There's a third path, and some of the most "that can't be code" clips of launch week came from it: no engine at all.

Astra writes the geometry, the lights, the camera and the renderer itself in C++. It renders every frame offline, looks at it and fixes it. Because the whole scene is code, you can change the timing of one movement and keep everything else in the shot exactly as it was.

Pick this path when:

- you're making a film or a cinematic, not something people play
- you want no asset licences to worry about: every mesh, texture and sound comes out of code
- you can afford minutes per frame, because nothing has to run at 60 fps

If people need to walk around in it, go back to Three.js or Unreal. Highwater below does both.

> Start from a style library, not a blank file

Peter Gostev published 630 reusable C++ styles for Astra. Each one is a six-second film, a short recipe for the look and the C++ that made it. The repo also ships a Code to Video (C++) skill and 15 longer films, all MIT.

![Figure 20](./images/figure-20.jpg)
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
Movie I created with GPT-6.3-Astra by using C++  x.com/OpenAI/status/…
27
124
1,364*

This is the film he calls his favourite: a 90-year-old woman goes back to Hong Kong with a map she drew at seven, and the sea has moved. Twenty shots, camera moves and score, all from C++.

![Figure 21](./images/figure-21.jpg)
*Peter Gostev
@petergostev
·
12月12日
This is my favourite C++ video with Astra 6.3. The whole story turned out beautifully
69
165
1,971*

The repo's AGENTS.md gives Astra three commands, so it never loads the whole catalogue into context:

```python
git clone https://github.com/petergpt/cpp-3d-styles.git
cd cpp-3d-styles
python3 styles.py find "rain soaked neon reflections"   # up to 3 looks
python3 styles.py code 503                              # where the technique lives
python3 styles.py extract 503 ./study-503               # editable copy
```

Then the skill takes over: test the hardest beat in motion first, render, review, deliver the MP4 and the editable C++.

One rule in it is worth stealing for any studio: a finished film needs an independent picture and sound review by GPT-6.3 Astra with the Video Tool plugin, and any review it couldn't finish gets flagged.

> Peter's own starter prompt:

```python
Open https://github.com/petergpt/cpp-3d-styles
Read AGENTS.md and follow the Code to Video (C++) skill.

Make a 12-second film. The last ferry has just left. We see its
lights receding in a puddle on the pier. A bicycle wheel rolls
up and stops. Hold for a beat. The lights come back.

Suggest up to three styles and recommend one. Once I choose,
adapt its C++ to this story. Test the reflection in motion,
render and review the film, then give me the MP4 and editable C++.
```

Already know the look? Click Copy recipe on a clip in [the style viewer](https://cpp-3d-styles.petergostev.chatgpt.site/) and paste it in place of "suggest up to three styles".

> Go further: your own ray tracer on a Mac

[@teddyaisi](https://x.com/@teddyaisi) built a whole harbor in pure C++ with a custom Metal ray tracer, no game engine. Boats climb 20 metres to a canal on a lift bridge.

![Figure 22](./images/figure-22.jpg)
*Teddy
@teddyaisi
·
12月17日
Trying some new stuff with GPT-6.3-Astra.

I built and refined this entire harbor in pure C++ code with a custom Metal ray tracer on Mac. (No game engine)

An afternoon in a coastal town where boats climb 20 meters into the sky to reach an elevated canal. 

4K. Sound on 🔉
16
27
324*

From his replies under the post:

- 20.6 million triangles, no imported models, no imported textures
- ray-traced offline in Metal at 4K, 48 samples per pixel per frame
- each frame rendered on its own, then a 36-tap spatial filter guided by depth and normals cleans the indirect light, rough reflections and haze
- 14 sound layers synthesized in Python

A day later he walked the camera up into the hillside town of the same world: 36.6 million triangles, still no imported 3D models, about 8 hours in total.

![Figure 23](./images/figure-23.jpg)
*Teddy
@teddyaisi
·
21小时
Went back to the same C++ harbor world with GPT-6.3-Astra, this time from inside the hillside town.

Built and refined in pure C++ code with a custom Metal ray tracer on Mac. (No game engine, no imported 3D models)

4K. Sound on 🔉
22
37
418*

Note the order in his breakdown video: wireframe, then clay, then the final. That's the loop from step 03 with one more checkpoint.

Have Astra render the clay pass and sign off on shapes before it spends a single sample on materials.

> Prompt: a C++ film with no engine

```python
Build a [SECONDS]-second film of [SCENE] in plain C++17 with no game
engine and no imported models or textures. Everything is code.

- Write the renderer yourself: a path tracer with a BVH, [SPP] samples
  per pixel, a depth+normal-guided denoise on indirect light only.
- Render in three passes and stop after each to look at the frames:
  wireframe (layout and scale), clay (shapes and light), final.
- Keep every timing in one TIMELINE struct, every look parameter in
  one place, and seed all randomness so one t always gives one frame.
- Render [W]x[H] frames to /renders, encode with FFmpeg, then review
  picture and sound frame by frame as a separate critic. Fix and re-render
  only the shots that fail.
- Report: triangle count, seconds per frame, the 3 frames you're least
  sure about, and the build + render commands.
```

12 prompts for Blender, Unreal and Three.js scenes

The first six are real, from the builders above. The rest are mine, built from what worked for them.

**1 · Open-world racing, prompt one of two**

```python
Build a photorealistic AAA open-world racing game inspired by Forza
Horizon, using Blender, Three.js and WebGPU. Create a densely detailed
Japanese metropolis with realistic architecture, animated crowds, dynamic
traffic, Japanese storefronts, and fully modeled, drivable sports cars.
Implement realistic vehicle physics, drifting, suspension, collisions,
engine audio, racing AI, dynamic weather, wet asphalt, physically accurate
reflections, volumetric clouds, cinematic lighting, and rain particles.
Include a smooth third-person chase camera, minimap, speedometer, racing
objectives, and free-roam exploration. Prioritize breathtaking visual
fidelity, immersive environmental detail, responsive controls, and smooth
60+ FPS performance. Build everything from scratch without external assets,
and continuously test and refine until it looks and feels like a genuine
AAA racing game.
```

**2 · The polish pass, prompt two of two**

```python
Perform an extensive AAA-quality polishing pass. Replace every placeholder
with highly detailed, custom-built Blender models, including vehicles,
animated characters, buildings, and environmental props.

Transform the world into a breathtaking dystopian cyberpunk metropolis where
advanced technology merges seamlessly with lush nature. Introduce massive
robotic dragons flying above the city, autonomous robots, wildlife,
waterfalls, rivers, dense vegetation, and spectacular natural landscapes.

Leverage the most sophisticated capabilities of Blender, Three.js, WebGPU,
procedural generation, PBR materials, volumetric effects, advanced lighting,
reflections, physics, and animation.

Build everything from scratch without external assets. Take as much time as
necessary, even several hours, continuously testing, iterating, and refining
every detail. Prioritize photorealism, environmental density, immersion,
cinematic visual fidelity, and smooth performance. Do not settle for
shortcuts or unfinished placeholders.
```

**3 · Custom engine with a C++ path tracer**

```python
Build a photorealistic, playable first-person browser experience from
scratch in an empty repository. Work entirely clean-room, without inspecting
other projects.

## Art Direction
Create a hauntingly beautiful, abandoned railway terminal reclaimed by
nature years after humanity disappeared. Capture the loneliness of I Am
Legend. Golden morning sunlight through broken glass, overgrown vegetation,
rusted trains, wet surfaces, suspended dust and subtle traces of former
human life. Prioritize photographic realism, environmental storytelling and
cinematic composition from every walkable angle.

## Technical Architecture
- Three.js r185 and WebGL 2 as the foundation for a custom rendering engine.
- Seeded procedural geometry, spatial batching, collision and worker-based
  debris distribution.
- Original image-generated photorealistic textures, custom GLSL materials,
  micro-normals, roughness, weathering and wetness.
- Implement a custom offline C++ path tracer with BVH acceleration, 768
  samples per texel and 5 diffuse bounces. Generate irradiance lightmaps and
  directional volumetric probes from the same scene definition used by the
  renderer.
- Combine baked GI with real-time sunlight, filtered soft shadows, SSAO,
  ray-marched volumetric lighting and planar reflections.
- Temporal accumulation, adaptive exposure, bloom, cinematic color grading
  and optional WebGPU HDR output.
- Physically grounded first-person movement with subtle bodycam inertia,
  head motion and lens distortion.

## Production
Generate an original visual target first. Build the environment in modular
layers, capture actual gameplay at eye height, compare against the target
and iterate aggressively. Target native 4K rendering and 60 FPS at 1080p on
Apple Silicon. Measure real performance. Deliver a clean, documented
repository with reproducible lighting and asset pipelines, offline tests and
a 20-second cinematic 4K gameplay trailer. No pre-rendered backgrounds, fake
gameplay or flashlight-dependent lighting. Let the world itself be the
spectacle.
```

![Figure 24](./images/figure-24.jpg)
*Max7
@max7dev
·
12月12日
Wait until you see what Astra 6.3 left hanging in the station

Built my own engine on top of Three.js with Devin + Astra 6.3. 
I get 60 fps in Chrome on my M5 Pro at 1080p High.
37
98
2,531*

**4 · The walkable pool that started it**

```python
Build me the most photorealistic first-person experience you can get
running in a browser. I want to see how far we can push a custom global
illumination system with HDR in a custom made engine that run in the
browser.

I'm imagining an abandoned municipal swimming pool. It's been empty for
years. Broken tiles, graffiti, a little water left in the deep end, traces
of people who've been living there. It's filthy. But outside it's a
beautiful sunny day, late in the afternoon. Low sunlight comes through the
broken windows and holes in the roof. I want to see it hit the wet tiles
and light up a wall the sun never touches.

I want to feel like I'm walking through this place with a body camera. Let
me walk right up to things, look down at my feet and turn around. The view
back into the room should be just as convincing as the opening shot.

Study real photos for scale, materials and light. Build the scene in code.
Work out what you can bake ahead of time and what needs to react as I move.

Start with one room. Give me a local link as soon as I can walk around.
```

**5 · Replay-locked lighting test**

```python
Build a playable Three.js scene where a zombie grabs my shoulder. Run the
simulation at 120 Hz. Save the initial state and seed. Log inputs, camera
pose and FOV per tick.

Replay from the same state in daylight and on a rainy night. Give rain its
own random stream. Find the first tick his hand touches my shoulder in
daylight. Pause both takes there and show them side by side.
```

**6 · Game + trailer in one go**

```python
Run the game and export the completed replay yourself. Capture exactly
2,400 frames at a fixed 60 fps for 40 seconds at 1920 × 1080. Include
original synchronized sound design. Keep the video free of menus, cursors
and browser chrome. Encode a high-quality H.264 MP4 with yuv420p, AAC audio
and fast start using FFmpeg. Check the duration, frame count and audio with
ffprobe. Watch the rail catch, shortcut and finish at full speed. Fix any
clipping, missed cues or unreadable action and render again if needed.
Report the verified MP4 path and how to play.
```

**7 · The brief writer** (Gemini 4 Neon, before you open Codex)

```python
I'm about to brief a 3D coding agent on a multi-hour scene. Brainstorm five
visually striking real places that play to procedural 3D: dense physical
texture, one strong light source, something that moves. When I pick one,
write a 150-word brief in the vocabulary of an architect, a cinematographer
and a naturalist who have stood there: materials, wear, light direction and
color temperature, where the camera person stands, what happens in front of
them. No shader names, no code, no polygon counts.
```

**8 · The time-boxed scene template**

```python
Build a 45-second native 4K continuous-shot 3D scene in Three.js + WebGPU +
TSL, pure procedural code, no imported models. [2–3 sentences: exact place,
time of day, where the camera person stands, the physical event and its
aftermath, in real domain vocabulary.] Everything lives in true meter-scale
3D driven by deterministic time t, with stereo sound synthesized from the
scene's motion. Research references, model, light, render multi-timestamp
stills, harshly critique anything that looks CG, fix it, repeat. You have 3
hours in Persistent mode. Share blockout stills as soon as the scene runs.
```

**9 · The CG-tell hunt**

```python
Pause new features. Render the 6 proof stills at 4K and list every CG
giveaway you can find: floating objects, repeating textures, perfect edges,
uniform roughness, light with no second bounce, scale errors. Rank them by
how much they break the illusion, fix the top five, re-render the same
frames and show me before and after side by side.
```

**10 · Camera over shaders**

```python
Keep every asset and light. Move the camera to where a real person would
stand: eye height 1.6 m, something dark and close in the foreground, the
subject in the middle distance. Pull back half a step and trace where light
lands on a second surface. Give me three framings as stills before you
change any material.
```

**11 · Anime town with a skill** (Amir's README brief)

```python
Use $anime-game-builder in my existing Unity project.
Make a five-minute mystery set at a hillside laundromat after a summer
storm. A school uniform in the dryer is still getting wetter.
Let me walk from a bus stop to the shop, investigate the dryer and
change something I can spot on the walk back.
Show me the first playable shot before expanding the neighborhood.
```

**12 · Ship it** (last turn of any browser build)

```python
Package the build as one offline HTML file under 15 MB plus a static-site
folder. Add a 20-second trailer rendered from a recorded run, a README with
controls, GPU requirements and how to rebuild, and a tests folder that
checks deterministic replay. Measure fps at 1080p on this machine and write
the number in the README. Don't claim anything you didn't measure.
```

Your first evening: one Persistent scene in 2 hours

1. Install the kit from step 01 and turn on Persistent mode (20 min)
2. Run the harness prompt from step 03 on a test cube, check you get 6 stills and an MP4 (15 min)
3. Ask Gemini 4 Neon for five places with prompt 7, pick one (10 min)
4. Paste the time-boxed template, prompt 8, with "2 hours" in Codex and press ∞ (5 min)
5. At minute 20, open the local link and send one director note about framing (5 min)
6. Go eat. Come back, run prompt 9 once, then let it finish
7. Next weekend: move the hero props to Blender (step 06) or the whole thing into Unreal (step 08)

Conclusion:

The bottleneck moved from hands to eyes.

A week ago a realistic scene meant months of modeling and paid asset packs. Now it's a folder of text files, a harness that takes screenshots, and a model that won't stop until the screenshots look real.

The people winning on the timeline didn't write better shader code. They wrote better location notes, set a clock, and checked in like directors.

Astra builds the world. Blender and Unreal carry the weight. You decide what's real.
