# Answers: Mock exam: 60 questions, 120 minutes

**M1: A** (task 2.2) It is a policy violation, so retrying cannot help and the agent needs something it can tell the customer.

**M2: C** (task 1.1) A cap should never be the primary stopping rule. Raising it moves the cliff; stop_reason states whether Claude is finished.

**M3: B** (task 2.1) Descriptions are the main selection signal and the cheapest root-cause fix. The others add infrastructure, rework or tokens first.

**M4: D** (task 1.4) Financial and identity rules need deterministic enforcement. Prompt changes reduce the rate but cannot guarantee zero.

**M5: A** (task 5.2) Clarify before acting. Heuristics risk the wrong account, and one question is cheaper than escalation.

**M6: D** (task 1.1) Model-driven loops choose each step from context, which ambiguous requests need. A fixed sequence can still finish, use hooks and share tools.

**M7: A** (task 1.4) Decompose, investigate in parallel and synthesise. Several issues alone are not an escalation trigger.

**M8: B** (task 1.5) Only interception before execution prevents the action. PostToolUse is too late, and descriptions and prompts are guidance.

**M9: A** (task 4.2) A few targeted boundary cases with reasoning teach judgement. Clear cases cover what already works.

**M10: D** (task 2.2) No match is a valid answer. Marking it as an error causes pointless retries or escalation.

**M11: C** (task 5.2) A policy gap is an escalation trigger. The agent should not invent a rule either way.

**M12: C** (task 5.1) Remove irrelevant data before it accumulates. Ignored fields still use tokens.

**M13: B** (task 3.2) argument-hint shows the expected parameters. The others control isolation, tools and file scope.

**M14: C** (task 3.1) Topic files stay shared and maintainable. Home folders are not shared, commands need invoking, and a contents list still loads everything.

**M15: D** (task 3.3) Glob rules match by file type wherever the file sits, and load only when relevant.

**M16: D** (task 1.7) Forking keeps the shared baseline and isolates each branch. One session mixes them, and new sessions repeat the analysis.

**M17: B** (task 3.4) Many files and several valid approaches are already known, so plan first.

**M18: A** (task 3.2) Personal skills live in the home directory, and a different name avoids clashing with the shared one.

**M19: B** (task 3.1) Prohibitions need enforced configuration. CLAUDE.md, rules files and skills are instructions that Claude may not follow.

**M20: A** (task 3.5) The interview pattern surfaces considerations such as invalidation before code exists.

**M21: A** (task 3.1) Diagnose before changing anything. /memory shows which instruction files are active.

**M22: D** (task 3.1) An action that must run every time needs a hook. A permission rule allows a command but does not trigger it.

**M23: D** (task 5.6) Attribution is lost when summaries drop the mapping. A URL list does not link claims to sources, and searching again may find different ones.

**M24: C** (task 2.3) Too many tools and out-of-role tools degrade selection. Restriction is stronger than advice.

**M25: A** (task 1.3) Subagents do not inherit conversation history. The complete findings must be in the prompt.

**M26: B** (task 5.3) Keep good work and be open about gaps. Stopping discards it, silence misleads, and restarting repeats finished work.

**M27: C** (task 5.1) This counters the lost-in-the-middle effect by using position and structure.

**M28: C** (task 1.3) Several Task calls in one response run concurrently. One per turn is sequential, and combining them loses parallelism.

**M29: C** (task 5.6) Dates let synthesis see a change over time. Dropping older sources loses the trend.

**M30: B** (task 1.2) If subagents did what they were assigned, the gap comes from what was assigned: decomposition was too narrow.

**M31: B** (task 1.2) Iterative refinement targets only the gaps. General knowledge is uncited, and doubling work is wasteful and untargeted.

**M32: B** (task 1.2) Partitioning scope prevents duplicated work. Deduplicating later still pays for it.

**M33: C** (task 2.5) Edit needs unique text. Read plus Write works when no unique anchor is available; Glob and Grep do not modify files.

**M34: C** (task 3.4) Explore keeps verbose discovery in its own context. Skipping discovery risks rework.

**M35: C** (task 1.5) Style preferences tolerate variation. Prohibitions, logging and blocking need guarantees.

**M36: C** (task 1.7) Stale tool results mislead. A fresh session with a curated summary is more reliable than resuming or forking outdated context.

**M37: A** (task 2.4) Use existing servers for standard integrations and keep custom work for team-specific workflows.

**M38: B** (task 2.4) User scope is for personal servers. .mcp.json is shared, and the other two do not configure servers.

**M39: D** (task 1.6) Open-ended investigation needs adaptive decomposition. Fixed or exhaustive plans spend effort regardless of evidence.

**M40: B** (task 1.1) Claude can only reason about results it is sent. Both the request and the result must be appended before the next call.

**M41: D** (task 2.4) Resources give visibility into available data without exploration. A tool per table worsens selection.

**M42: B** (task 2.1) Keyword-sensitive instructions can override good descriptions. Review the system prompt.

**M43: D** (task 5.4) Structured state outside the conversation survives a crash. In-context state does not.

**M44: A** (task 2.1) Purpose-specific tools with clear contracts remove ambiguity. The tool is already being selected; its purpose is the problem.

**M45: A** (task 3.6) These flags make Claude Code itself stop the run. Prompts and review files do not enforce limits.

**M46: A** (task 4.6) Cross-file issues are invisible to per-file passes. An integration pass sees them.

**M47: A** (task 1.6) Known, predictable steps suit prompt chaining. Dynamic decomposition adds variability with no benefit.

**M48: D** (task 4.6) This is attention dilution. Focused passes fix depth, and an integration pass covers interactions.

**M49: D** (task 4.1) Explicit criteria with examples anchor classification. Averaging hides the missing definition.

**M50: C** (task 4.1) A noisy category damages trust in accurate ones. Disable it, fix it, then restore it.

**M51: C** (task 3.6) Schema-enforced JSON is machine-readable. Bullets need fragile parsing, --batch is not a real option, and no -p can hang.

**M52: B** (task 4.3) The required field pushes the model to fill it. Invented IDs can pass a digit check.

**M53: D** (task 4.4) Self-correction needs the source, the attempt and exactly what was wrong.

**M54: C** (task 4.5) custom_id isolates failures, and the cause must be fixed. Unchanged documents fail again.

**M55: A** (task 4.5) Worst case is interval plus 24 hours: 28, 32, 36 and 48. Only 4-hour windows meet 30 hours.

**M56: D** (task 5.5) Sampling high-confidence output measures its true error rate and finds novel patterns. Low-confidence review never sees them.

**M57: B** (task 2.3) Forced selection guarantees that specific tool. any lets Claude pick another, permanent forcing blocks enrichment, and order guarantees nothing.

**M58: B** (task 4.4) This is a semantic error. Comparing stated and calculated totals exposes it; schema checks cannot.

**M59: D** (task 4.2) Examples of varied structures fix recognition. Forbidding null invites invented values.

**M60: A** (task 4.3) 'other' plus detail stays structured while allowing new cases. Free text loses consistency.

