# Optimizing Repositories for Coding Agents

- **Author:** Lars Grammel (@lgrammel)
- **Published:** 2026-12-10T09:52:17.000Z
- **Source:** https://x.com/lgrammel/status/2130963806859796921

---
This guide explains how to structure a repository for coding agents, whether used interactively or in automated workflows. It draws on my experience working with coding agents and building the AI SDK software factory.

Coding agents can produce different solutions to the same task. A well-structured repository helps steer those solutions toward the project’s conventions, architecture, and quality requirements by making the intended approach easy to discover, follow, and verify.

Three parts of the repository work together to provide that direction:

- The **codebase** itself provides concrete examples, established patterns, and boundaries for changes.
- **Guidance**, including AGENTS.md and skills, makes requirements, conventions, and workflows explicit.
- **Guardrails**, including formatters, linters, type checks, and tests, automatically check requirements and provide feedback.

These parts should evolve together. As agents change the codebase, they should also update guidance and guardrails where needed so that future work builds on accurate instructions and reliable checks.

You can adopt these practices incrementally in an existing repository, strengthening its structure, guidance, and checks as you work.

The repository should only be changed by capable coding agents that follow the repository guidance, including AGENTS.md and applicable skills. The goal is to keep the repository in a high-quality, consistent state. Manual code changes and the use of custom agents that ignore the repository setup should therefore be avoided.

## Codebase

A codebase is both what coding agents work on and a blueprint for their changes. Its structure should make the context needed for a change easy to identify and limit how much agents must understand at once.

The following attributes help agents understand the intended design and make changes with predictable effects:

**Discoverability.** Names should reflect the project’s terminology, related code should be grouped together, and source files and tests should follow a predictable layout. This helps agents locate functionality through search and file inspection without exploring large parts of the repository.

**Consistency.** Similar problems should be solved in similar ways, using shared conventions for module organization, error handling, and data access. This lets agents apply what they learn across the codebase without choosing between competing approaches.

Because agents may reproduce existing patterns, fix recurring problems and avoid unnecessary workarounds. Document the rationale for necessary exceptions so that agents understand when they apply.

**Explicitness.** Use descriptive names and typed interfaces to make responsibilities, inputs, outputs, and expected errors clear. Represent valid states with types, mark optional values explicitly, and validate external data against schemas. Pass configuration and service dependencies explicitly, and make database writes, external calls, and other side effects easy to identify.

**Modularity.** Components should have focused responsibilities, clear public contracts, and limited coupling. Dependencies should follow a clear direction, and components should interact through public interfaces without relying on each other’s internals.

This lets agents change a component by understanding its implementation and the contracts it depends on. These boundaries limit how far changes propagate, keep testing and review focused, and reduce overlapping edits when agents work in parallel.

**Simplicity.** The path from an entry point to the behavior it triggers should be straightforward to follow. Unnecessary layers, indirection, and special cases make it harder for agents to reason about changes. Abstractions should capture meaningful concepts and reduce how much an agent needs to understand at once.

**Verifiability.** Code should be structured so agents can check its behavior against clear expectations. Keep core logic independently testable, make dependencies such as clocks and external services controllable in tests, and define invariants and expected outcomes explicitly.

This lets agents validate changes through focused, repeatable checks. Actionable errors and observable state changes help agents diagnose failures and understand unexpected behavior.

Prefer **frameworks** and **libraries** whose design and conventions reinforce these attributes. Strong typing, explicit dependencies, clear module boundaries, and functional patterns such as pure functions and immutable data are useful ways to achieve them.

As agents make local implementations easier to build and verify, set a **high bar for external dependencies**: their benefits should clearly outweigh security exposure, update and integration work, and any loss of implementation context.

## Guidance

Agent guidance consists of documents inside the repository that explain how coding agents should approach their work. It makes project requirements, conventions, and procedures explicit, reducing the context agents must reconstruct themselves.

Guidance should be concise and organized by scope. Start with guidance loaded into context, then provide pointers to supporting documentation agents can consult as needed:

**AGENTS.md.** Use AGENTS.md as the entry point for essential instructions, a brief project overview, and repository-wide checks required before completing work. Include pointers to relevant skills and supporting documentation. This gives agents enough context to begin a task and find more detailed guidance without loading everything at once.

**Skills.** Skill descriptions help agents identify relevant guidance before loading full instructions and should state when each skill applies. Use skills to package reusable workflows, specialist knowledge, and engineering principles, such as investigating code, reviewing designs, or changing database schemas.

Include relevant procedures, decision criteria, and checks. Reference development guidelines for shared conventions.

**Requirements and domain concepts.** Document the project’s requirements and the domain concepts that shape its behavior. Define key terms and explain the rationale behind significant constraints. This helps agents understand expected behavior and what their changes must preserve.

**Architecture map.** Identify the main modules and their responsibilities, with links to relevant source directories and tests. Give agents clear starting points for investigating common changes.

**Development guidelines.** Document conventions that may not be obvious from individual files, including rules specific to particular components and necessary exceptions. Explain their rationale and link to examples where useful. This helps agents apply project conventions consistently without having to infer them from scattered implementations.

Treat guidance as a **maintained part of the repository**, with clear ownership and the same review expectations as other project changes. Agents should update it when their work changes the assumptions or procedures it documents.

## Guardrails

Guardrails are automated checks of the codebase that report errors and violations of project requirements. Coding agents can use their feedback to correct problems, then rerun the checks to verify their changes.

These checks should run in the coding agent’s development loop and in CI, and provide enough information to reproduce and diagnose failures.

- **Code formatting.** Automatic code formatting is a baseline and should be activated on all relevant file formats to keep the codebase consistent.
- **Lint rules.** Linting should be configured with strict rule settings, few exclusions and suppressions, and violations treated as errors. This strengthens enforcement of project conventions and reduces unwanted variation in agent output.
- **Architectural checks.** Checks for allowed dependencies, circular dependencies, and access to private module internals constrain agents to work inside the existing architecture.
- **Dead code analysis.** Automatic dead code detection helps agents remove unused code, keeping the codebase lean and reducing irrelevant context.
- **Type checks.** Coding agents can make much stricter type checking practical by taking on the work of maintaining types and resolving violations. Types should accurately describe valid inputs, outputs, and states, giving agents reliable context while catching errors that more permissive codebases would allow.
- **Tests and verification.** Expand test coverage and use additional testing techniques where they improve confidence in important behavior. Choose techniques such as property-based testing, fuzzing, and integration testing according to the behavior and failure risks being checked. Coding agents can reduce the effort required to create and maintain these tests, making them practical in more parts of the codebase.

Hooks and CI should run **shared, repository-defined checks**: hooks provide immediate feedback while the agent is working, and CI independently runs the same checks on submitted changes and reports the results to reviewers.

Guardrails need to remain **fast enough to support the agent’s development loop** as verification frequency and coverage increase.

For tests, this means addressing performance bottlenecks in test and production code and enabling parallel execution. For linting and formatting, it means choosing tools that enforce the required rules efficiently.

## Conclusion

These practices help you maintain quality and consistency as you delegate more work to coding agents. Adopt them incrementally, using recurring mistakes and review feedback to guide improvements. Keep the codebase, guidance, and guardrails aligned as the repository evolves so future changes are easier to verify and review.
