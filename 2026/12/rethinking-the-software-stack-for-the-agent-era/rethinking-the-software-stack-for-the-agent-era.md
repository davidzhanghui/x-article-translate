# Rethinking the Software Stack for the Agent Era

- **Author:** phucld (@phucledien)
- **Published:** 2026-12-10T05:04:06.000Z
- **Source:** https://x.com/phucledien/status/2130891283178913967

![Cover](./images/cover.jpg)

---
I agree with [@poteto](https://x.com/@poteto)'s take on how software engineering is evolving.

As coding becomes increasingly accessible, engineers can gain more leverage by building the languages, libraries, frameworks, and abstractions that others build upon.

But this got me thinking about something else.

If coding agents are becoming increasingly responsible for implementation, shouldn't we rethink the software stack they build on top of?

## From developer experience to agent-native engineering

![Figure 1](./images/figure-01.jpg)

We've spent years improving developer experience.

Frameworks, libraries, scaffolding tools, package managers, and platforms have made building software significantly easier.

I particularly like the idea behind Better-T-Stack: a composable stack where developers can choose the technologies that work best for them.

What would a similar stack look like if we designed it around the needs of both humans and coding agents?

I think it should have six fundamental characteristics.

## 01. Language agnostic

![Figure 2](./images/figure-02.jpg)

A better engineering stack shouldn't require everyone to adopt a new programming language.

TypeScript, Go, Rust, and Swift have different strengths, ecosystems, and use cases.

Instead of standardizing the implementation language, we could standardize the engineering contracts around it.

Architecture boundaries, module interfaces, specifications, and verification requirements could share a common foundation while being enforced through language-specific tooling.

Different languages. Shared engineering principles.

## 02. Composable capabilities

![Figure 3](./images/figure-03.jpg)

Adding a capability to a project should mean more than installing a dependency.

Imagine adding a payment capability that comes with:

- Implementation primitives
- Public interfaces
- Architectural boundaries
- Domain invariants
- Verification requirements

The coding agent doesn't need to rediscover these engineering decisions every time it implements a feature.

The same idea could apply to authentication, databases, background jobs, observability, and other capabilities.

Developers should also be able to introduce their own capabilities without redesigning the entire stack.

Capabilities should bring engineering guarantees, not just code.

## 03. Deep modules

![Figure 4](./images/figure-04.jpg)

One concept I find particularly relevant to coding agents is deep modules, described in John Ousterhout's *A Philosophy of Software Design*.

A deep module provides substantial functionality through a relatively simple interface.

For humans, this reduces cognitive load.

For coding agents, it can also reduce the amount of context they need to understand before making a change.

Consider a payment module.

An agent implementing a checkout feature shouldn't necessarily need to understand transaction management, retries, idempotency, reconciliation, and every internal database operation.

It should be able to work with a well-defined public interface and understand its guarantees.

We shouldn't optimize for smaller files alone.

We should optimize for smaller reasoning surfaces.

## 04. Enforceable architecture

![Figure 5](./images/figure-05.jpg)

Architecture often lives in documentation, diagrams, conventions, or the heads of experienced engineers.

With coding agents, documentation alone is not enough.

An agent might produce working code while introducing forbidden dependencies, bypassing module boundaries, or duplicating functionality that already exists elsewhere.

These changes can accumulate even when every individual feature appears to work.

What if architecture became an explicit, machine-checkable contract?

We could define which modules can communicate, which dependencies are permitted, and which interfaces must remain stable.

Agents would still have the freedom to determine how to implement a feature, but architectural violations could be detected automatically.

Architecture should be enforced, not merely documented.

## 05. Executable specifications

![Figure 6](./images/figure-06.jpg)

Natural language is great for communicating intent, but important requirements should also be expressed in forms that machines can verify.

Consider a simple financial invariant:

An account balance must never become negative.

Instead of repeatedly explaining this requirement to the coding agent, we could encode it through a combination of:

- Type systems
- Domain contracts
- Property-based tests
- State machine specifications
- Model checking
- Formal proofs

Not every feature needs formal verification.

But critical business logic, financial operations, authorization, and complex state transitions could benefit significantly from stronger guarantees.

The objective is to specify what must be true without unnecessarily prescribing how the implementation should work.

## 06. Layered and independent verification

![Figure 7](./images/figure-07.jpg)

Passing tests is useful, but correctness has many dimensions.

I imagine an engineering stack with multiple complementary verification layers:

1. Syntax and type checking
2. Static analysis and code quality
3. Architectural constraints
4. Behavioral and property-based testing
5. System-level testing and simulation
6. Model checking and formal verification where applicable

The appropriate layers would depend on the project and its requirements.

There's another important consideration: who controls the verification process?

If the same agent implementing a feature can freely modify the tests, weaken the architecture rules, or bypass required checks, passing verification becomes less meaningful.

Verification policies should be protected, independently executed, and tied to the exact revision being evaluated.

Changes to those policies should follow an explicit approval process of their own.

The agent produces the implementation. The verification system produces the evidence.

## Constrain correctness, not intelligence

![Figure 8](./images/figure-08.jpg)

I don't think the solution is to surround coding agents with increasingly complicated workflows.

Models will continue to improve, and rigid orchestration can eventually limit their capabilities.

Instead, I'd like to explore engineering environments that give agents more freedom to solve problems while preserving the properties that actually matter.

Let agents choose their implementation strategies, algorithms, debugging approaches, and internal refactoring decisions.

Enforce the business invariants, architectural boundaries, security requirements, and compatibility guarantees that the resulting software must satisfy.

## Beyond code generation

![Figure 9](./images/figure-09.jpg)

None of these engineering concepts are particularly new on their own.

What's interesting is how they could come together into a composable, language-agnostic stack designed for agent-driven software development.

As generating code becomes cheaper, the ability to specify, constrain, verify, and safely evolve software may become increasingly valuable.

Perhaps that's where software engineers can find their next source of leverage.

Not just building more software, but building better foundations for how software gets built.

Designed for humans.
Built with agents.
Verified by machines.

Inspired by [@poteto](https://x.com/@poteto)'s thoughts on the evolving role of software engineers:

[https://x.com/poteto/status/2130810986537885779](https://x.com/poteto/status/2130810986537885779)
