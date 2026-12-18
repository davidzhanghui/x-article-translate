# 7 practical ways to review massive agent-generated PRs

- **Author:** Google Cloud Tech (@GoogleCloudTech)
- **Published:** 2026-12-17T16:45:20.000Z
- **Source:** https://x.com/GoogleCloudTech/status/2133604470655180843

![Cover](./images/cover.jpg)

---
Agent loops can generate thousands of lines of code in minutes, turning a routine coding session into a 10,000-line or 200,000-line pull request. Reading every line sequentially from top to bottom does not scale when the volume of generated code outpaces human attention.

Small PRs are still the best engineering practice. Before you review a massive PR, verify that it actually needs to be that large. Ask whether it can be split into smaller PRs or rewritten with less code to solve the same problem.

When a large PR is unavoidable, you can slice your review across **seven targeted layers** using interactive and multimodal workflows with Gemini.

To make this concrete, this guide walks through a workflow used on a real 11,000-line, 24-file pull request for the [open-source repo-walkthrough tool.](https://github.com/GoogleCloudPlatform/devrel-demos/pull/1567)

![Figure 1](./images/figure-01.jpg)

**By:** [**@ykdojo**](https://x.com/@ykdojo)**, Senior Developer Relations Engineer, Google Cloud**

![Figure 2](./images/figure-02.jpg)

## 1. Run automatic one-shot AI code review with severity voting

Start with automated triage before you open a single file. If your repository has an automated AI reviewer, let it post initial comments tagged with risk or severity levels.

For high-volume codebases, a single reviewer often produces too much noise. A stronger pattern is running multiple AI reviewers in parallel and having them vote on severity, so only issues that multiple reviewers agree on get flagged in your PR thread.

## 2. Interrogate the diff with interactive code review

One-shot comments catch surface bugs, but they don’t build your mental model of how a change works. Instead of passively scrolling through 24 files, open the PR in with your coding agent (like Antigravity) and review it interactively.

Ask targeted questions directly against the diff and follow up when an answer feels incomplete:

**Example prompts:**

> *"Summarize how this PR changes the data flow across the modified modules."
> 
> "Why is this state transition guaranteed to be true here?"
> 
> "Can this function be simplified without changing behavior?"
> 
> Pairing direct questions with a traditional side-by-side diff lets you jump straight into the riskiest modules while skipping boilerplate.*

## 3. Audit test coverage through TESTING.md

Reading dozens of generated test files line by line slows down reviews. Instead, have your AI assistant generate a TESTING.md file that summarizes every test suite run in the PR, what behaviors each suite verifies, and how the tests were executed.

Review TESTING.md first to check for missing edge cases or mocked-out assertions. Once you spot a questionable test scenario, open that specific test file directly to inspect the implementation. You can view an example in [TESTING.md](https://github.com/GoogleCloudPlatform/devrel-demos/blob/main/agents/repo-walkthrough/TESTING.md).

## 4. Inspect system structure with repo-walkthrough

Passing unit tests does not guarantee clean architecture. To check whether a large PR introduces awkwardness in the architecture, inspect the codebase structure visually.

The open-source [repo-walkthrough](https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/repo-walkthrough) tool turns a repository or PR diff into an interactive graph and video walkthrough. You can click through nodes to trace how files connect or watch the generated walkthrough to get a fast architectural overview before signing off.

## 5. Catch UI regressions with automated visual QA checks

For web applications, code diffs rarely reveal layout bugs like overlapping buttons, clipped containers, or low-contrast text. Manual click-testing across multiple viewports is slow and easy to skip.

Automate this layer by running your web app simultaneously across three viewports like your phone, tablet, and laptop.

Have Gemini sub-agents inspect all three viewports in parallel using both screenshots and video recordings. A coordinator agent can then collect the findings, filter out false positives, and report only actionable UI defects back to you.

## 6. Reduce reading fatigue with audio review

After staring at diffs and PR notes for hours, everything starts to blur and you end up skimming. Instead, use audio instead by converting long text into an audio-review webpage that pairs each paragraph with audio playback and a completion checkbox.

If you’re more of a podcast or audio person, this format might help you catch logical gaps that you could miss when reviewing just pure text.

## 7. Run a final reliability, simplicity, and security pass

Once the architecture, tests, and UI look solid, do one last pass to make sure the code is as clean and reliable as it needs to be.

You can do this by prompting your AI assistant to:

- Simplify over-engineered code
- Remove dead code and unused imports
- Generate tests with varied data types for data-intensive pipelines

![Figure 3](./images/figure-03.jpg)

*I think of code review like eating a watermelon. It used to be that you could eat the whole watermelon because PRs used to be small. But with a large PR, the best you can do is slice it in different ways*

## Don't give up on reviewing large PRs. Try it for yourself:

Try this approach to slice massive PRs in different ways, rather than reading them from a single angle. Instead of looking at a PR as one giant black box, think of it as a set of smaller components. Start by checking how those components connect, then use your AI assistant to dig into any part you're unsure about.

![Figure 4](./images/figure-04.jpg)

This way, even with a 10,000-line PR, you can get a solid understanding before you merge it into production.

**You can inspect the real PR used in this workflow and run the open-source walkthrough tool on your own repositories:**

- [Explore the open-source skill](https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/repo-walkthrough)
- [Inspect the example 11,000-line PR](https://github.com/GoogleCloudPlatform/devrel-demos/pull/1567)
