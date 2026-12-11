# intro to verification engineering

- **Author:** Szymon Rybczak (@SzymonRybczak)
- **Published:** 2026-12-10T15:22:33.004Z
- **Source:** https://x.com/SzymonRybczak/status/2131046918667030686

![Cover](./images/cover.png)

---
Everyone is talking about verification, and how we're all verification engineers now. What does that actually mean?

Models are good enough now that writing code isn't the bottleneck. Agents write code insanely fast, so the hard part has moved elsewhere: knowing whether what they built actually works.

That makes a clear, stable foundation matter more than ever. Clean codebase. Lint rules. Types. Tests. CI. Good guidelines for your agent.

> **Quoted post — lauren (@poteto), Oct 17:**
> how do you trust your agents' work more? copy this post/link and give it to your @bot or agent!
>
> 1. codebase improvements: this is just good software engineering - better architecture, stronger types and invariants, clear boundaries. agents love to copy what exists and take the...

Static analysis checks code without running the app: types and lint rules belong here. End-to-end tests exercise the running app. Both contribute to verification, catching different kinds of mistakes.

## don't become your agent's manual qa

Without a real verification layer, human review becomes the bottleneck. You end up opening preview deployments, clicking through the app, taking screenshots, and pasting errors back into chat with a "fix this."

That manual work grows with every agent you add. Verification engineering means turning recurring corrections into checks the agent can run itself, leaving you more time for product decisions and review that needs your judgment.

## traditional testing doesn't scale to agent speed

Most end-to-end testing was built for a slower world. When agents are shipping changes constantly, there is simply too much code and too much UI churn to maintain brittle, hand-scripted suites.

Tweak a layout or adjust a flow and scripted tests break for the wrong reasons. Teams either spend all their time fixing selectors or stop trusting the suite altogether.

## verification is the feedback loop

Verification gives coding agents feedback while they're still working on a change.

The better the feedback loop, the better the signal an agent gets. Types and linters catch code-level mistakes. End-to-end tests tell the agent whether the app really works for a user. When an agent can run those checks itself and see what broke, it can iterate and fix its own work before a human ever looks at the diff.

For that loop to actually work, your checks need three things:

- 1️⃣ **Trustworthy.** A flaky test is worse for an agent than no test at all. Faced with a false failure, an agent will happily start editing working code just to make the red check go away.
- 2️⃣ **Fast and local.** Your agent should be able to run the relevant checks locally while working on a change. Start with types and lint, then test the affected user flow. End-to-end tests take longer, so keep the local run focused and leave broader coverage to CI.
- 3️⃣ **Actionable signal.** A raw `Timeout waiting for #⁠submit-btn` forces the agent to guess. Showing the step that failed, the state of the screen, and the trace gives it what it needs to fix the real bug.

## how we solve this with e2e

We built e2e around those three requirements.

**1️⃣ trustworthy: deterministic and agentic in the same test**

One thing we learned building tools for agents at [@e2e](https://x.com/e2e): some tests need to be fully deterministic, and some need to be agentic.

My favorite example is sign-up vs. onboarding. Sign-up rarely changes, so a deterministic test is perfect. Onboarding changes all the time because you keep iterating on conversion. That's where you need an agent that can adapt to those changes on its own.

With e2e, both live in the same test:

```ts
import { test, expect } from "e2e";

test("new user signs up and finishes onboarding", async ({ app, screen, agent }) => {
  await app.open("/signup");

  // Deterministic: sign-up rarely changes
  await screen.getByLabel("Email").fill("ada@example.com");
  await screen.getByLabel("Password").fill("correct-horse-battery");
  await screen.getByRole("button", "Sign up").tap();

  // Agentic: onboarding changes all the time
  await agent.act("complete onboarding for a small engineering team");

  // Deterministic: pin down the outcome
  await expect(screen.getByRole("heading", "Dashboard")).toBeVisible();
});
```

Because `agent.act()` follows a goal rather than hardcoded selectors, you don't get false failures every time onboarding changes. And because the final `expect()` is still deterministic, a green run actually proves the user reached the dashboard.

2️⃣ **fast and local: cached replay right next to your code**

These tests live in your repo and run locally on your machine or in CI with the same command. During development, you and your coding agent can run just the test for the flow you're changing.

The [replay cache](https://e2e.com/docs/cache) saves the actions from a passing `agent.act()` step once a later check confirms the result. A cache hit replays those actions without model calls for that step, reducing the time and token cost of repeated runs. The app still has to execute the flow, and cache misses or failed replays bring the agent back in. Agentic assertions also run live each time.

**3️⃣ actionable signal: built for coding agents**

When a test fails, e2e gives you and your agent the exact step that broke, the state of the screen, and [a trace to debug the failure](https://e2e.com/docs/debugging). Through `e2e`'s [skill and MCP server](https://e2e.com/docs/coding-agents), tools like Claude Code, Codex, or Cursor can run the suite themselves, open your app after making a change (or run `e2e explore` before opening a PR), and add a regression test in the same diff.

And for these foundations to be widely adopted, they need to be easy to use and open source, so people can build on top of them and plug them into their agents, software factories, and workflows.

## where to start

Start with the fundamentals you already know: strict types, lint rules, and a clean CI pipeline. Then pick one critical user flow in your app and start with a command, or by giving your agent a [quickstart page](https://e2e.com/docs/quickstart).

```bash
npx e2e init
```

*Originally published at* [*e2e.com/blog/intro-to-verification-engineering*](https://e2e.com/blog/intro-to-verification-engineering)
