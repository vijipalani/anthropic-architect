# Answers: Drill questions: 30, one per task statement

**D1: B** (task 1.1) Text and tool requests can arrive together, so text is not a completion signal. stop_reason is. A prompt rule, phrase matching and a fixed count all leave the wrong signal in place.

**D2: B** (task 1.2) The coordinator should select subagents by query complexity. Shorter prompts and caching leave the unnecessary work in place, and direct calls lose observability and control.

**D3: D** (task 1.3) Subagents are spawned through the Task tool, so the coordinator must be allowed to use it. Subagents do not need it, and they do not share a session.

**D4: B** (task 1.4) People without the transcript need a structured handoff they can act on. Raw logs, one message or a sentiment score make them restart the investigation.

**D5: D** (task 1.5) A PostToolUse hook normalises every result deterministically before Claude reads it. The others depend on Claude converting correctly each time.

**D6: A** (task 1.6) Open-ended work needs dynamic decomposition. A fixed list or single pass cannot respond to what is discovered.

**D7: B** (task 1.7) Most context is still valid, so resume and point to the changes for targeted re-analysis. Saying nothing leaves stale content, and starting over wastes good work.

**D8: A** (task 2.1) The cause is overlapping names and descriptions. tool_choice any forces a call, not the right call.

**D9: B** (task 2.2) Structured errors let the agent retry transient failures and explain business ones. One blanket retry limit harms recoverable cases, and an empty result hides failure.

**D10: A** (task 2.3) any guarantees a tool call while Claude picks the schema. auto permits prose, and forcing the invoice tool is wrong for other documents.

**D11: D** (task 2.4) Project scope shares the server through git, and variable expansion keeps the secret out. CLAUDE.md does not configure servers.

**D12: C** (task 2.5) Grep searches contents. Glob matches file names, and reading everything wastes context.

**D13: C** (task 3.1) User-level files are personal and never travel with the repository. Root and rules files are shared.

**D14: C** (task 3.2) context: fork runs the skill in an isolated context and returns the result. The others do not isolate output.

**D15: D** (task 3.3) A glob-scoped rule applies by file type anywhere and loads only when relevant. Eight copies drift, the root file always costs context, and a skill can be forgotten.

**D16: A** (task 3.4) A clear, single-location fix does not need planning, exploration or alternatives.

**D17: D** (task 3.5) Concrete examples remove the ambiguity that prose leaves. More prose repeats the method that failed.

**D18: C** (task 3.6) Claude needs prior findings to avoid repeating them. The alternatives miss new issues, lose history or cut reviews arbitrarily.

**D19: A** (task 4.1) Specific categorical criteria improve precision. Vague caution and uncalibrated self-ratings do not.

**D20: B** (task 4.2) Few-shot examples are the strongest tool for consistent format when instructions alone fall short.

**D21: C** (task 4.3) Schemas guarantee structure, not meaning. Arithmetic and misplaced values need semantic validation.

**D22: D** (task 4.4) The information is not in the source, so no retry can recover it. Estimating would invent data.

**D23: D** (task 4.5) Batches suit latency-tolerant work. They have no latency guarantee and do not support multi-turn tool calling.

**D24: B** (task 4.6) The authoring session keeps its assumptions. A fresh instance questions the code; more effort in the same context does not remove the bias.

**D25: C** (task 5.1) Transactional facts belong outside the summary. More frequent summarising compresses them again.

**D26: B** (task 5.2) An explicit request for a person is honoured at once, without investigation first.

**D27: A** (task 5.3) Access failures and empty results mean different things. The coordinator needs the failure type to retry or annotate a gap.

**D28: A** (task 5.4) This is context degradation. Notes outside the conversation survive it; loading everything makes it worse.

**D29: A** (task 5.5) An aggregate can hide a weak segment. Averages and overall gains hide it too.

**D30: C** (task 5.6) Keep conflicts visible with attribution. Averaging invents a figure; choosing or omitting hides the disagreement.

