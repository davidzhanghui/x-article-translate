# Layered, concurrent PTC in MiniMax Code, and how it compares with other designs

- **Author:** RonnyHe (@Ronny_MiniMax)
- **Published:** 2026-12-21T03:32:13.000Z
- **Source:** https://x.com/Ronny_MiniMax/status/2134854426276049236

![Cover](./images/cover.jpg)

---
Having a model write code that calls tools is no longer a new idea. The appeal of PTC (Programmatic Tool Calling) is easy to see. The model writes a program that loops, runs calls in parallel, and filters results. Intermediate output stays in the sandbox, and only what the model actually needs comes back. Compared with calling one tool per turn, checking the result, and deciding the next step, this saves round trips and keeps intermediate output out of the context.

But two PTC setups can behave very differently. On Terminal-Bench 4.1 Coding, we compared against a common, naive setup (DSH 0.3.0-rc.2 in PTC mode): the model gets a single top-level run_code, and 20+ tools are bundled into a 25.8 KB static TypeScript declaration that goes into the system prompt in full. Its turn count didn't go down. It went up, and its solve rate dropped.

This post covers two things. First, how MiniMax Code (MCode below) implements layered, concurrent PTC today. Second, how a few representative PTC designs in the industry work, and where they match or differ from ours.

## Where an agent's cost goes

Take a task that runs for K model calls. The cost is roughly the sum of three parts:

- **Every turn rereads what came before.** Each request rereads the system prompt, the tool definitions, and the history prefix. Most of this hits the cache and is counted at 0.1x, but as turns pile up it still grows quadratically with the number of turns.
- **Intermediate results stay in the history.** Read a large file, run a grep, run the tests, and thousands of lines of raw output land in the conversation. Every later turn pays for them again, and the context hits the compaction threshold sooner.
- **Every extra round trip pays for another inference start.** Each request means another round of thinking and action generation.

Native turn-by-turn tool calling suffers because K gets large and every intermediate result goes into the history. PTC targets exactly these two problems: it packs many calls into one program and keeps intermediate results in the sandbox.

Just swapping the top level for a single run_code doesn't guarantee either of those, and it can add cost of its own. Here is a comparison on the 17 Terminal-Bench 4.1 Coding tasks that were valid across all runs, with the same model and settings (MiniMax-M4, Anthropic protocol, 1M context, 128K max output, effort: max):

| Setup | Solve rate | Model calls per solved task | Effective tokens per solved task | Median time |
| --- | --- | --- | --- | --- |
| MCode 0.8.8 (layered, concurrent PTC) | 58.82% (10/17) | 187.4 | 6.55M | 86.4 min |
| Claude Code 2.1.337 (native multi-tool) | 58.82% (10/17) | 201.2 | 7.27M | 95.6 min |
| DSH 0.3.0-rc.2 (single-entry 25.8 KB static-SDK PTC) | 41.18% (7/17) | 402.7 | 13.52M | 87.2 min |
| DSH 0.3.0-rc.2 (native 22 tools) | 29.41% (5/17) | 502.0 | 16.08M | 87.9 min |

Against DSH 0.3.0-rc.2's single-entry static-SDK PTC, MCode used 52% fewer effective tokens and 53% fewer turns per solved task, with a solve rate 17.6 points higher. Against Claude Code 2.1.337's native multi-tool calling, the solve rate was the same, while using fewer effective tokens (Claude Code used 11% more) and a shorter median time.

With only 17 tasks, one or two tasks flipping changes the solve rate a lot, so read these numbers as a trend, not a precise ranking. They do show one thing: whether PTC saves anything depends on how it's built.

![Figure 1](./images/figure-01.jpg)
*Figure 1: Terminal-Bench 4.1 Coding comparison across four setups*

## The architecture: five layers

MCode's layered, concurrent PTC breaks down into five layers. Each one targets a line in the cost ledger above, or a trap that makes the model burn extra turns:

1. A three-tier tool surface: decide which tools stay at the top level, which move into programs, and which are unlocked on demand.
2. Inputs and cross-step state: fewer program errors and reruns, and intermediate results that don't have to return to the context.
3. An output funnel: programs can read large results inside the sandbox, while the model gets back only a trimmed return value.
4. Prefix cache: keep the tool catalog and the prefix as stable as possible within a session.
5. Concurrent scheduling and permissions: calls inside a program can run in parallel, but each one still goes through permission checks.

![Figure 2](./images/figure-02.jpg)
*Figure 2: Five-layer architecture of MiniMax Code's layered, concurrent PTC*

## 1. A three-tier tool surface

The first question for PTC is which tools the model can call directly at the top level, and which it can only call from inside a program. We arrived at our split by experiment: which tools go into programs, and which stay at the top level, changes how the model actually uses them.

Today the tools fall into three tiers.

**Top-level control plane.** Tools that change the session structure, need a definition read first, or interact with the UI or the user stay at the top level: task / task_append for dispatching and appending subagents, tool_search / skill for unlocking tools on demand and loading skills, plus ask_user, show_widget, update_goal, and wrap_up.

Keeping task at the top level came from an experiment. One experimental version moved it into run_code. In evaluation, subagent delegation dropped noticeably and follow-up appends stopped happening, so the next version moved it back. tool_search and skill stay at the top level because the model has to get the unlocked tool definition or the skill text first, and only then can it write a correct program on the next turn.

**High-frequency data plane in the sandbox.** The busy tools, read, write, edit, grep, glob, and bash, are provided as a typed SDK built into run_code.

task_output / task_query / task_stop, which inspect, query, and stop background tasks, live in this tier too and were removed from the top level entirely. In earlier versions they were still at the top level. Measured there, each session had about 1.8 extra requests spent purely waiting, right after a top-level task_output, with no score gain. "Wait a bit and check again" is better handled by blocking inside the program.

**On-demand long tail, kept out of the SDK declaration.** 50+ MCP tools, plus connector, browser, and scheduled-task tools, are not written into run_code's static TypeScript declaration. This tier works with tool search: the model unlocks what it needs with tool_search, then calls it directly from the program, for example await tools["mcp__..."](args). The extra MCP invocation gateway used outside PTC mode was removed.

This pays off in two ways. First, tool-definition overhead at the start drops by about 85%. Second, when slow-starting MCP servers attach one after another, the run_code definition doesn't change with them, so the prefix cache stays intact.

![Figure 3](./images/figure-03.jpg)
*Figure 3: Three-tier tool surface*

## 2. Fewer broken programs, and state that stays out of the context

PTC moves some of the burden from calling tools to writing programs, and a broken program means a rerun, which is cost too. We did three things about it.

**inputs: skip JS string escaping.** Stitching multi-line edit snippets, ${...}, backticks, LaTeX backslashes, or complex shell scripts into JS string literals easily breaks on escaping. run_code accepts a JSON object, inputs, at the top level, and the host injects it as a read-only globalThis.inputs. The text passes through standard JSON once and never through JS lexical escaping.

**store / load: state across steps.** The QuickJS worker that runs the program doesn't persist across turns, so the host provides store(key, value, desc) and load(key). Larger intermediate results stay on the host side, out of the context. If the program is aborted or canceled, that write is rolled back automatically. When a session is rolled back or forked, the store is rebuilt from the turns that are still alive.

**Save scripts and reuse them.** A program can be saved as an .mjs script. Before writing, a static check rejects disallowed imports such as node:*. Scripts saved by a subagent are passed back to the parent session, and later runs take a path plus arguments, with no need to regenerate the code.

## 3. Wide inside, narrow outside: the output funnel

PTC saves context because intermediate results never enter the history. But the program itself often needs the full raw output, for example to read a multi-megabyte file and then filter it. So we apply two different limits, one inside the program and one outside.

**Wide inside.** Child calls made from a program skip the narrow truncation meant for the model (16,000 tokens, 2000 lines, 24 KiB). Through a structured side channel that is never written to the history, the sandbox receives the raw content without line numbers, or structured results, up to 8 MiB per call. The program can read a large file into memory and aggregate it. If one child call returns more than 16 MiB, only that call is marked as too large; the rest of the program keeps running.

**Narrow outside.** The session history stores only the outer run_code call and its return. Output from intermediate child calls stays in the sandbox. When the return value exceeds 64 KiB, we don't just cut off the head. We once saw parallel searches lose the last 3 of their result sets that way. Instead, the value goes through four structured compression passes in order: shorten long strings while keeping their head and tail, keep the first and last array elements, keep the first and last object keys, and collapse levels that are too deep. Short strings such as URLs, IDs, and paths are kept. The full return value is saved in the session directory and can be read back later.

**Images take a separate path.** Image Base64 never enters the QuickJS heap. UI and browser actions inside a program skip the default per-step automatic screenshot, and consecutive screenshots of the same window or desktop are deduplicated, keeping only the latest frame.

**A separate limit for UI display.** Copies of child-call output shown in the streaming UI and kept in local storage are capped separately at 32 KiB (24 KiB from the head plus 8 KiB from the tail). This avoids stalls from reading tens of megabytes when switching pages in a long session.

![Figure 4](./images/figure-04.jpg)
*Figure 4: Wide-inside, narrow-outside output funnel*

## 4. Locking the prefix cache

Whatever the earlier layers save can be given back if the prefix cache keeps breaking. So PTC puts a few hard constraints on the prefix.

**The mode is fixed when the session is created.** Whether PTC is on is decided at session creation. After that, toggling the switch mid-session, a subagent waking up, or a background task returning results won't change the tool catalog. Switching is allowed only at the natural break where summarization-based context compaction rebuilds the prefix. The prompt that restores PTC after compaction is injected temporarily as a hidden message, so it doesn't alter the prefix itself. The recorded prefix cache hit rate stays above 98.5%.

**What if the model calls a moved tool directly at the top level?** Models sometimes call read or bash directly at the top level out of habit. The host neither rejects the call with an error nor adds the tool back to the top-level tool list, because adding it back would change the prefix. It catches the call, fixes argument types along the way (numbers or booleans turned into strings, arrays collapsed into the wrong shape), and runs it as normal. It only appends a short reminder to the end of the result telling the model to call it from run_code next time. In measurement, the share of cases where the model went back to run_code on its next step rose from 48% to 88%.

## 5. Concurrent scheduling and permissions

**Reads and writes are scheduled differently.** When a program fires several calls at once with Promise.all, read-only tools run truly in parallel, up to 4 at a time. Writes, shell commands, and UI actions queue up and run one at a time. A queued write also blocks reads that arrive after it, so writes don't starve.

**Script compute and data movement are budgeted separately.** QuickJS is limited to a 64 MiB heap and 1,000 ms of pure script compute. Time the host spends parsing and copying megabytes of JSON doesn't count against the script's budget.

**Permissions stay in the loop.** Every child call from a program goes through the host's permission checks and hooks in full. Time spent waiting for the user to approve is not counted against the batch's time limit; it is extended automatically.

**Failures don't kill the whole program.** When a child call fails, it returns a result object with the error instead of throwing and aborting the program.

## What happens in one run_code

Putting the layers together, one run_code goes roughly like this:

1. The model calls run_code at the top level with the code and, optionally, inputs.
2. The host injects inputs into the sandbox, and QuickJS starts running, with compute counted against the 1-second budget.
3. The program calls built-in tools through the SDK, or long-tail tools unlocked through tool_search. Every call goes through argument validation, hooks, and permission approval. Read-only calls run up to 4 at a time; writes run one at a time.
4. Child-call results come back to the sandbox as raw content under the larger limit, where the program filters and aggregates them. Intermediate results needed across steps go to the host side with store.
5. The program finishes and returns only its final value to the model. Values over 64 KiB are truncated structurally, and the full result is saved to disk.
6. The session history gains just this one outer call-and-return pair, and the prefix stays unchanged.

![Figure 5](./images/figure-05.jpg)
*Figure 5: Execution lifecycle of a single run_code call*

## How others build PTC

PTC as a pattern now has several public implementations. They target different settings and make different trade-offs. Below are two representative ones, described as their official docs and blogs describe them.

Anthropic: a managed Python container behind the API

Anthropic's Programmatic Tool Calling builds on its code execution tool. The developer includes the code execution tool in the request and adds allowed_callers: ["code_execution_20260120"] to any tool that should be callable from code. Claude writes Python and runs it in a sandboxed container. Inside the code, tools appear as async Python functions, so they can run in parallel with asyncio.gather.

Execution works differently from a local harness. When the code calls a tool, execution in the container pauses, and the API returns a tool_use whose caller field says which code execution it came from. The developer's application runs the tool and sends the result back through the API, and the code continues from where it paused. Intermediate results never enter Claude's context; only the code's output goes back to the model. If the program issues several calls at once, one response can carry several pending tool_use blocks, and the application returns all of their results in a single message.

A few details line up with the questions we care about:

- **How tools are exposed.** allowed_callers can say direct only, code only, or both. The docs recommend picking one or the other for each tool to give the model clearer guidance. They also note that the field guides the model rather than blocking direct calls at the API level, and should not be treated as a security boundary. Tools provided by an MCP connector, and the computer use and browser use toolsets, cannot be called from code.
- **State across turns.** A container can be reused in later requests by passing its ID. Containers expire 30 days after creation. After about 5 minutes of inactivity a container is checkpointed, and a later request with its ID restores it. Anthropic's earlier post, "Code execution with MCP," also notes that a code execution environment with filesystem access can write intermediate results to files and keep state across operations.
- **Where it fits.** The docs say it suits fan-out or parallel work over many items, large tool results that can be filtered or summarized first, and retrieval-heavy tasks. It helps little with strictly sequential workflows where each step depends on the model reasoning over the previous result. On τ²-bench, where each turn makes one or two sequential tool calls, scores were unchanged and cost was about 8% higher.

This design suits API developers: no sandbox to maintain, tools run in the developer's own application, and Anthropic manages the container and execution.

Cloudflare: V8 isolates at the edge

In its September 2025 blog post "Code Mode: the better way to use MCP," Cloudflare proposed converting MCP tool schemas into a TypeScript API with doc comments and having the model write code against it. In that design, the model saw a single tool that executes TypeScript, and the TypeScript definitions for the whole API were loaded into the context. The post also noted that future improvements could let the agent search and browse the API more dynamically. The code runs in a V8 isolate, a fresh one per execution that starts in milliseconds. The sandbox has no internet access and can only reach its connected MCP servers through bindings that represent them. Calls go back to the agent loop over RPC, which dispatches them to the right MCP server.

In Cloudflare's current Agents docs, which mark Code Mode as experimental, the outer tool the model sees is called codemode. Its description lists the configured connector namespaces, such as github, but no longer includes every method's schema. Inside the sandbox, a codemode global offers search(), which searches methods and saved snippets and returns ranked paths, and describe(), which returns the TypeScript documentation for a given path. This keeps the full tool catalog out of the initial context.

A few other design choices:

- **State.** The docs say the executor itself stores no state, and a resumed execution reruns the code in a new isolate. Execution records, call logs, pending approvals, and saved snippets are stored by the runtime in a Durable Object's SQLite storage.
- **Approvals.** When the code reaches a method that requires approval, the runtime records the pending action and aborts the current pass. After the user approves, it reruns the same code. Calls that already ran return their recorded results, and the approved action runs at that point. Because replay requires calls to happen in the same order, the docs suggest issuing connector calls sequentially when an execution might pause: concurrent calls in Promise.all can arrive in different orders across passes and cause replay to diverge.
- **Reuse.** Code that ran can be saved as a snippet and called later through [codemode.run](https://codemode.run/)().

Isolates start fast and cost little, which suits spinning up a separate sandbox at the edge for every piece of generated code. Approvals wait across requests by aborting and replaying.

Side by side

| Dimension | Single-entry static-SDK PTC | Anthropic PTC | Cloudflare Code Mode | MCode layered, concurrent PTC |
| --- | --- | --- | --- | --- |
| Runtime | Varies by implementation | Anthropic-managed Python sandbox container | V8 isolate, a new one per execution pass | Local QuickJS, limited to a 64 MiB heap and 1 second of script compute |
| Tool exposure and prefix | One top-level run_code; a 25.8 KB static TypeScript declaration for 20+ tools in the system prompt | allowed_callers marks each tool as direct only, code only, or both | The 2025 blog design loaded the whole API definition into context; current docs list only connector namespaces, with methods looked up on demand via search / describe | Three tiers: control tools stay at the top level, high-frequency tools become a built-in SDK, long-tail tools stay out of the declaration and are called in the program after tool_search unlocks them |
| Intermediate results | Varies by implementation | Intermediate results stay out of context; only the final code output reaches the model | In the blog, the program outputs through console.log(), and the logs go back to the agent when it finishes | Inside the program, a child call can read up to 8 MiB of raw content; return values to the model over 64 KiB are truncated structurally |
| State across turns | Varies by implementation | Containers can be reused by ID and expire 30 days after creation | The executor stores no state; the runtime keeps execution records and snippets in SQLite | store / load keep intermediate state on the host side; scripts can be saved as .mjs and reused |
| Concurrency and permissions | Varies by implementation | Tools are async functions and can run in parallel with asyncio.gather; execution pauses on a tool call, and the application runs it and returns the result | The runtime intercepts calls, which can require approval; approvals work by abort and replay; sequential calls are suggested when a pause is possible | Read-only calls run up to 4 at a time, writes one at a time; every child call goes through the host's permission checks, and the clock pauses while waiting for approval |

![Figure 6](./images/figure-06.jpg)
*Figure 6: Architectural comparison of four PTC designs*

Each design fits the setting it was built for. Anthropic's targets API developers: the sandbox is managed server-side and tools run in the developer's application, so it pauses and resumes. Cloudflare's is built on edge isolates, which emphasizes light, fast sandboxes, and uses bindings to limit what the code can reach to the connected services. MCode is a coding agent with long sessions, where tools read and write files and run commands directly. So we care most about three things: local permission checks that never get skipped, a prefix that stays stable across a long session, and separate size limits for results inside and outside the program.

Single-entry static-SDK PTC hands every tool definition to the model at once, so the model can see all tools from the start. The cost is a larger set of definitions to carry at the beginning. We moved long-tail tools to on-demand unlocking and kept them out of the run_code declaration, which cut about 85% of the tool-definition overhead at the start. It also means the run_code definition doesn't change as MCP servers attach.

## Looking back

The idea behind PTC is simple. Making it actually save cost is the hard part. From our implementation and the other designs, a few things stand out:

- How tools are exposed to the model decides whether it really uses programs. It also decides how many definitions the model carries at the start, and whether the prefix changes when the tool set changes.
- Intermediate results should stay in the sandbox, but the program inside needs the full raw content. So the limits inside and outside the program need separate thought.
- Where cross-turn state lives varies: reusing a container, runtime storage, or store / load on the host side. Each gives intermediate results that must survive across steps a stable home that doesn't take up context.
- How concurrency and approvals fit together depends on where tools run and how long approvals wait.

This is how we do it today, and there's still plenty to refine. If you're working on tool calling for agents, we'd like to hear how you've approached PTC and what trade-offs you made.
