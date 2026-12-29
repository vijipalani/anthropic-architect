# The six exam scenarios

You get four, chosen at random. Prepare all six.

## 1. Customer support resolution agent (Domains 1, 2, 5)
**Setup:** Agent SDK with `get_customer`, `lookup_order`, `process_refund`, `escalate_to_human`. Target: 80%+ first-contact resolution.
**Expect:** verification before refunds, refund limits, similar tools confused, when to escalate, facts lost in long chats.
**Best instincts:** gate or hook for money and identity; better descriptions for wrong tool; explicit criteria for escalation.
**Practise aloud:** A customer has a refund, a billing dispute and a password issue in one message. Describe your design.

## 2. Code generation with Claude Code (Domains 3, 5)
**Setup:** A team using slash commands, CLAUDE.md and plan mode.
**Expect:** where a file belongs, rules for scattered test files, plan or direct, long-session drift.
**Best instincts:** repository for shared, home directory for personal; glob rules for file types; plan mode for architecture.
**Practise aloud:** One developer gets different behaviour from the rest. How do you diagnose it?

## 3. Multi-agent research system (Domains 1, 2, 5)
**Setup:** A coordinator with search, document analysis, synthesis and report subagents. Output must be cited.
**Expect:** missing topics, lost citations, timeouts, conflicting statistics, slow round trips.
**Best instincts:** check the decomposition; pass context explicitly; structured errors; keep both conflicting values.
**Practise aloud:** One of three searches times out. What does each agent do, and what does the report say?

## 4. Developer productivity (Domains 2, 3, 1)
**Setup:** An agent exploring unfamiliar code with built-in tools and MCP servers.
**Expect:** Grep or Glob, failed Edit, too many tools, resources, `.mcp.json` scope, resume or fork.
**Best instincts:** explore incrementally; resources for catalogues; community server for standard systems.
**Practise aloud:** Trace how a refund flows through a codebase you have never seen.

## 5. Claude Code in CI (Domains 3, 4)
**Setup:** Automated reviews, test generation and pull request feedback.
**Expect:** hanging jobs, structured output, false positives, duplicate comments, batch or real time, run limits.
**Best instincts:** `-p` with a JSON schema; explicit criteria; independent reviewer; per-file then integration.
**Practise aloud:** Developers ignore the review bot. What do you change first, and why?

## 6. Structured data extraction (Domains 4, 5)
**Setup:** Unstructured documents to validated JSON for downstream systems.
**Expect:** invented values, totals that do not add up, useless retries, batch failures, misleading averages.
**Best instincts:** nullable fields; semantic validation; retry only when the source has the answer; accuracy by type and field.
**Practise aloud:** Accuracy is 97%. What do you need to see before removing human review?
