# Uber SWE Benchmark: Scoring Coding Agents on Our Own Merged Pull Requests

- **Author:** Uber Engineering (@UberEng)
- **Published:** 2026-12-16T17:05:34.000Z
- **Source:** https://x.com/ubereng/status/2133247173173408237

![Cover](./images/cover.jpg)

---
Summary

More than 70% of pull requests at Uber are now attributed to local or cloud coding agents, and weekly agentic requests grew 15 times between February and October 2026. Each of those sessions runs on a model someone chose, and public leaderboards can’t say which model is best on our code. We built the Uber SWE Benchmark from pull requests that our own engineers merged in 3 Uber monorepos, scored 19 models from 4 vendors on 1,075 tasks, and measured cost per task next to score. Four findings apply to any company making this choice.

- **Test on your own tasks**. Each task replays a real change in a sandbox, and the agent's patch must build, pass the original tests, break nothing else, and stay in scope before its quality is reviewed.
- **There’s no single best model**. On go-code, 7 models share the top rank, and while enterprise rates vary, our internal cost per task swung by more than a factor of 5, for scores that can’t be told apart.
- **List price doesn’t tell you what a task costs.** In our data, one model lists at twice the price of another and costs less per task, because it reads about half as many tokens, at a similar score. Cost per task has to be measured alongside quality.
- **Testing speed matters because models change every few weeks.** Benchmarking one model took about 3 days on developer machines. It now takes under 2 hours.

## Introduction

More than 70% of pull requests at Uber are now attributed to local or cloud coding agents, and weekly agentic requests grew 15 times between February and October 2026. Engineers use them interactively in Claude Code™, OpenAI Codex™ and OpenCode™, and a growing set of managed agents opens pull requests, reviews code, and triage alerts with an engineer reviewing the result. Each of those sessions runs on a model someone chose, and new models from several labs arrive every few weeks. Each new model changes score, cost, and speed at the same time.

Public leaderboards answer part of the question. Their tasks come from open-source repositories that are a small fraction of the size of our monorepos, they don’t use our build system, and most of them grade a patch only on whether tests pass. We built the Uber SWE Benchmark, also called *UberBench*, to score coding agents on the work our engineers do, in the repositories where they do it.

UberBench has 1,075 tasks mined from merged pull requests across 3 Uber monorepos: 34% in go-code (Go), 39% in java-code (Java), and 28% in uber-one (Python). Each task replays a real change from its base commit inside a sandbox. The agent's patch must build, pass the hidden tests from the original pull request, break nothing else and stay in scope, and then its quality is reviewed. We have run 19 models from 4 vendors on all 3 repositories and swept reasoning effort across over 60 model and effort settings on go-code.

This blog covers why we built the benchmark, how tasks are built, how patches are graded and scored, how the benchmark runs, what the results show, and how we use them.

Results are from the benchmark dashboards as of November 7, 2026. Costs for other vendors are list price multiplied by tokens used, which is a lower bound, and are marked with an asterisk (*). Model names are the vendors' public names.

## Why We Built Our Own Benchmark

Agent sessions at Uber run in four layers, described in more detail in our blog about [running the software factory efficiently](https://www.uber.com/us/en/blog/efficient-software-factory/). Table 2 lists them. In the specialized layer, each agent has a defined unit of work, so each has a cost per unit of work.

![Figure 1](./images/figure-01.png)

As more work moves into managed agents, the choice of model moves from the engineer to the agent. That choice has to be made per task type. For each specialized agent, we take the narrowest task it performs, build a benchmark for that task, and run the model on the Pareto frontier of score and cost. UberBench is the benchmark for the code-generation task.

## Why a Coding Benchmark Is Hard to Build

A typical language-model evaluation sends one prompt, receives one answer, and compares it with a reference or asks a judge. It runs in seconds and needs no environment. A coding-agent task is a full engineering session. Table 3 compares the two.

![Figure 2](./images/figure-02.jpg)
*Table 2: A typical model evaluation compared with a coding-agent benchmark task.*

The massive scale of our repositories adds to the cost of every run. Across our three main monorepos (Go, Java, and Python), we track millions of files and tens of gigabytes of code. For example, a single go-code working tree is over 40 GB, meaning just setting up a clean environment takes significant time. The tasks themselves are also substantial: more than half of our measured go-code tasks changed over 100 lines of code.

![Figure 3](./images/figure-03.jpg)

## How We Build the Benchmark

Every task starts as a change an Uber engineer merged. Figure 3 shows the six steps that turn it into a graded task.

![Figure 4](./images/figure-04.jpg)

**Selecting Pull Requests**

A merged pull request gives a base commit and a gold diff. For go-code, selection started from about 50,000 coding-agent sessions, which produced about 1,075 candidate pull requests. Only merged pull requests were kept, and pull requests with no human review comment were dropped, so every task has passed human review once already. The go-code corpus has 363 tasks: 243 from coding-agent sessions and 120 mined from pull request history. java-code has 416 tasks and uber-one has 296, and both are built with the same method as go-code.

**Rewriting the Instruction**

A pull request description usually describes the solution, so it’s rewritten as what a teammate would be told before starting: the goal and not the method. For example, a description that names the new entity, its fields and the method to add becomes an instruction that states only the behavior to build. However, when a hidden test calls a new exported name, the instruction can’t reveal it, so the agent has to choose a compatible name.

**Isolating the Environment**

Each task gets a pinned environment: the repository at its base commit, the toolchain, and dependency caches. Our first runs used git worktrees on shared developer machines, and four shards sharing one machine hit stale git index locks. Each run now gets its own clean environment, described later.

**Extracting Tests and Validating the Task**

The gold diff is split into the fix, which is held out, and the tests, which become the oracle. Scope limits on files and lines are recorded, and each changed package gets one Bazel test target.

Before a task enters the corpus, it must pass a validity check on a clean checkout at the base commit. The gold tests alone must fail, or the oracle proves nothing; this check caught a pull request whose test only renamed fixtures. The full gold patch must then build, test, and lint clean. Each check is a Bazel round trip of 5 to 20 minutes on a cold target, which makes validation the main cost of building tasks.

**Guarding Against Leaks**

Two kinds of leak would inflate scores. The first is the answer itself. The gold tests are held out from the agent, and gate B3 fails any patch that edits tests. The checkout sits at the base commit, but the solution commit is still reachable in git history, so runs block the git commands that reveal it: log, reflog, rev-list, blame, listing other branches, and showing any commit other than HEAD. We added the block after an early run showed a model reading the solution commit that way. In the plan evaluation, the coders receive neither the gold patch nor the git history.

The second is training data. The tasks come from private repositories and aren’t published, so they aren’t in public datasets. We can’t inspect what a vendor's model saw in training, so we do not claim that every model is seeing the tasks for the first time.

## Grading and Scoring

A model's patch is graded in two stages. Machine-checked gates decide whether the patch is correct, and a quality review scores how good a correct patch is. Figure 4 shows how the two combine into one score.

![Figure 5](./images/figure-05.jpg)

**Gates**

Table 4 lists the gates. Four run on every model patch, and a patch that fails any of them scores zero, however clean the code is. The fifth, B4, checks the task itself once, before any model runs, as described in the validation step above.

![Figure 6](./images/figure-06.png)

**Quality Review**

A patch that clears the gates is scored for quality in two ways. A uReview checklist review applies the same checks our code review agent applies to engineers' pull requests. An LLM judge compares the patch with the gold patch. The first rubric had four items, shown in Table 5. Each item is scored 1 to 5 and normalized, and the result is the median of three judge votes.

![Figure 7](./images/figure-07.png)

The judge reads the task instruction, the gold patch and the candidate patch, and decides whether the candidate solves the same underlying problem, even when the implementation differs. It returns one of four verdicts and a score from 0 to 1:

- **Equivalent**: the patch is fully equivalent to the gold patch
- **Partial**: the patch addresses only part of the problem
- **Different but valid approach**: the patch solves the problem in a different way that’s still correct
- **Incorrect:** the patch doesn’t solve the problem

Each patch's quality is the geometric mean of its uReview score and its judge score, so a patch has to do well on both. The judge's score is used as returned, except that a different but valid approach counts as 1.0, so a patch isn’t marked down for differing from the human solution. A patch the judge marks incorrect scores low on quality but isn’t zeroed, because only the gates can zero a patch.

**The Composite Score**

The leaderboard metric is the composite score S, the gate pass rate multiplied by the mean quality of passing patches:

S = P̂ × Q̄

gate pass rate × mean quality of passing patches

A model that passes more tasks with lower-quality patches can score the same as a model that passes fewer tasks with better patches, so we report the gate pass rate and the mean quality next to S. Table 6 shows three tasks from the pilot.

![Figure 8](./images/figure-08.png)

**Confidence and Ranks**

We compute a 95% bootstrap confidence interval for every score. On go-code the interval on S is about ±0.035, so two scores need to differ by about 0.07 before their intervals separate, and smaller gaps shouldn’t be read as a difference. Ranks follow the rule that Chatbot Arena and Scale use: a model ranks above another only when its lower confidence bound is above the other's upper bound. Models whose intervals overlap share a rank.

Two limits apply to every score. The judge is a Claude model and may favor output from Claude models; on go-code, though, GPT-6.2 Astra has the highest mean quality on passing patches (0.850, with Gemini 4 Neon at 0.849), ahead of Opus 5.5 (0.802), and GPT-5.6 Sol leads on uber-one. Run-to-run flakiness is about 3.8%.

## Running the Benchmark at Scale

We build on [Michelangelo](https://michelangelo-ai.org/), Uber's open-source ML platform, using [Uniflow](https://michelangelo-ai.org/docs/user-guides/getting-started/) for workflow orchestration and the [Michelangelo job controller](https://michelangelo-ai.org/docs/operator-guides/jobs/) to launch and track runs. Figure 5 shows the runtime. The job controller submits each run to Uber's Kubernetes® clusters as an ephemeral agent job. Each job runs the AES (Agent Execution Service) runtime, which provides the harness (Claude Code, Codex or OpenCode), the sandbox, credential isolation, sessions and tracing. Model calls go through our model gateway, and tool calls go through MCP and internal services.

One full pass of one model across the entire benchmark is 1075 agent sessions, each needing its own sandbox. The benchmark has to scale with tasks × models × harnesses × repeats, give every run a clean and reproducible environment, compare models fairly as models, harnesses, skills, and MCP servers change, and run agent-written code securely, because that code is untrusted.

Figure 5 shows the runtime. A job controller submits runs to Uber's Kubernetes® clusters. Each run is an ephemeral agent job running the AES (Agent Execution Service) runtime, which provides the harness (Claude Code, Codex or OpenCode), the sandbox, credential isolation, sessions, and tracing. Model calls go through our model gateway, and tool calls go through MCP and internal services.

![Figure 9](./images/figure-09.jpg)

Before this runtime, runs were replayed on developer machines with git worktrees, and one model took about 3 days. A full model run now takes under 2 hours. Batch infrastructure errors are below 2%, and a parity check showed gate agreement of 95% or better with the earlier published runs.

## What the Results Show

Reasoning-effort sweeps have only been run on go-code. Across all three repositories we have one setting per model: the effort level each model ran at on each repository, mostly medium or high. Figure 6 plots the combined score over all 1,075 tasks against cost per task, weighted by the number of tasks in each repository, and marks the models on the frontier.

![Figure 10](./images/figure-10.jpg)

**Rankings Change from One Repository to the Next**

Figure 7 shows the 19 models measured on all three repositories, plus GPT-6.3 Astra, whose java-code and uber-one scores are projected. Scores are lower outside go-code: with model strength held fixed, java-code scores come out at 0.62 times and uber-one at 0.65 times the go-code level.

![Figure 11](./images/figure-11.jpg)

**Token Price Does Not Predict Cost per Task**

Figure 8 lists the go-code models in order of cost per task, next to their list prices. Ranked by token price and ranked by cost per task, the broad order holds (Spearman rank correlation 0.73), but models at the same token price land far apart.

![Figure 12](./images/figure-12.jpg)

**Reasoning Effort**

The frontier in Figure 6 mixes models and effort levels. Figure 9 holds the model fixed and shows score, cost , and time by effort level for three models from three vendors.

![Figure 13](./images/figure-13.jpg)

- **Opus 5.5.** Low to medium adds 0.059 for $0.33 more per task and under a minute. Medium to max adds 0.037 for 6.8 times the cost, 4.5 times the time, and 8.4 times the output tokens.
- **GPT-6.3 Astra.** Max scores highest, at 0.764. It costs 2.1 times as much as high, which scores 0.751.
- **GLM 5.3-flash.** Low to medium adds 0.047 for $0.04. High scores the same as medium at the same cost.

With a ±0.035 interval, the differences above medium effort for GPT-6.3 Astra and GLM 5.3-flash may be noise. Opus 5.5 at medium effort scores 0.037 below its best setting, within the intervals of both, at a seventh of the cost.

## How We Use the Benchmark Today

Today, we use the benchmark for:

- **Model guidance.** Our internal model guidance pages draw on UberBench to advise on the most appropriate models for different use cases.
- **Access decisions.** Cost and other considerations are taken into account when determining access policies for different tools.
- **Cost reviews.** Cost per task from the benchmark feeds our regular AI cost reviews.

## What's Next?

Next, we plan to develop:

- **Managed-agent tasks.** We’re adding Minion pull requests as tasks, so model choices for Minion and our other managed agents can be made on tasks like theirs, alongside the A/B tests they run today.
- **Plan plus code.** We’re adding more plan writers and coders to the plan evaluation.
- **Grading.** We’re building per-task rubrics from each pull request's review thread in place of the four generic rubric items, and a panel of judges in place of a single Claude judge.
- **New entrants.** We’re testing four products for fit in our software factory, each scored the same way.

## Conclusion

Model choice at Uber is now a measured engineering decision made per task type. As managed agents take on more of the software life cycle, each gets a benchmark built from its own unit of work and runs the model on the frontier for that work. UberBench gives the code generation task that benchmark, built from our own merged pull requests and graded to the standard our engineers apply in review. We’ll extend the same method to the other stages of the life cycle.

## Acknowledgments

*Anthropic® is a registered trademark of Anthropic PBC. Claude Code™ and Claude® are trademarks of Anthropic, PBC.*

*Cursor® is a registered trademark of Anysphere, Inc.*

*Google Gemini® is a registered trademark of Google LLC.*

*Kubernetes®, and its logo are registered trademarks of The Linux Foundation® in the United States and other countries. No endorsement by The Linux Foundation is implied by the use of these marks.*

[*Moderne.ai*](https://moderne.ai/)*™ is a trademark of Moderne, Inc. All other product names, logos, and brands are the property of their respective owners.*

*Microsoft is a  registered trademark of the Microsoft group of companies.*

*OpenCode*™ *is a trademark of Anomaly Innovations, Inc.*

*OpenAI®, OpenAI Codex*™, *and its logos are registered trademarks of OpenAI®.*

*xAI™ is a trademark of SpaceXAI LLC.*

## Written By:

- **Uday Kiran Medisetty** is a VP, Distinguished Engineer at Uber, where he leads initiatives for engineering productivity (agentic coding, AI debugging, code reviews, and large-scale refactoring). He also co-leads the company-wide engineering community shaping Uber's architecture, culture, and standards.
- **Johannes Gehrke** is a Technical Fellow for AI at Uber, where he leads AI initiatives across the company. He is an ACM and IEEE Fellow and received the 2021 ACM SIGKDD Innovation Award.
- **Qiushen Wang** is a Senior Staff Engineer on the Uber AI Platform team, Michelangelo, building infrastructure for the ML platform across generative AI and core ML. Qiushen built the UberBench task corpus, scoring pipeline and dashboards.
- **Peng Liu** is a Staff Engineer on Uber Developer Platform, where he works on uReview, the agentic code review service, which is also used as scoring logic in UberBench, and on agentic bug fixing such as flaky test fixing, which contributes the hard task categories to UberBench. He also conducts research on agentic development more broadly.
- **Zheng Tang** is a Senior Engineer on the Uber AI Platform team, Michelangelo, leading the GenAI evaluation platform, covering both Uber external-facing agents and internal agents. He builds scalable, reliable, and cost-efficient batch evaluation pipelines that power UberBench and enable large-scale agent evaluation across Uber.
- **Daniel Yao** is a Senior Engineer on Uber's AI Platform team, Michelangelo. He built the Agent Execution Service (AES), the runtime that runs each benchmark task as a scalable, reliable and cost-efficient batch job and powers large-scale agent evaluation across Uber.

[https://www.uber.com/us/en/blog/uber-swe-benchmark/](https://www.uber.com/us/en/blog/uber-swe-benchmark/)
