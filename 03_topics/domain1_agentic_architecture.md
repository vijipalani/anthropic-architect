# Domain 1: Agentic Architecture & Orchestration (27%)

## 1.1 Agentic loops
**Know**
- The loop: send request, check `stop_reason`, run the requested tools, append results to the messages, send again.
- `tool_use` means continue. `end_turn` means finish.
- The full history goes back each time, including Claude's tool request and your matching tool result.
- Claude chooses the next tool from context. That differs from a hard-coded sequence.

**Traps**
- Ending the loop because the reply contains text. Claude can return text and a tool request together.
- Searching the reply for words like "done".
- Using an iteration cap as the main way to stop. A cap is a safety net only.

**Self-check:** A response holds "Let me check that order" plus a tool request. What do you do? *(Run the tool and continue; `stop_reason` is `tool_use`.)*

## 1.2 Coordinator and subagents
**Know**
- Hub and spoke: all communication goes through the coordinator, which gives one place for logging, errors and control.
- The coordinator decomposes, delegates, combines, and decides which subagents a query needs. Simple queries should not run the full pipeline.
- Give each subagent a distinct subtopic or source type to avoid duplication.
- Refinement loop: check the synthesis for gaps, send targeted follow-ups, synthesise again.

**Trap:** Report misses whole areas although every subagent succeeded. The coordinator's decomposition was too narrow.

## 1.3 Invoking subagents and passing context
**Know**
- Subagents are spawned with the `Task` tool. The coordinator's `allowedTools` must include `"Task"`.
- Nothing is inherited. Put complete prior findings in the subagent's prompt.
- `AgentDefinition` sets the description, system prompt and tool restrictions.
- For parallel work, emit several `Task` calls **in one response**, not one per turn.
- Pass structured data that keeps content separate from metadata (URL, document, page).
- Tell subagents the goal and quality bar, not a rigid procedure.

**Trap:** Synthesis output has no citations. Look at what the coordinator passed it.

## 1.4 Enforcement and handoffs
**Know**
- Prompt guidance has a non-zero failure rate. A programmatic prerequisite does not let the call through.
- Example: block `process_refund` until `get_customer` has returned a verified ID.
- Several issues in one message: split them, investigate in parallel with shared context, reply once.
- A handoff to a person includes customer ID, root cause, amount and recommended action. Assume they cannot see the transcript.

**Trap:** "Strengthen the system prompt" when the consequence is financial.

## 1.5 Agent SDK hooks
**Know**
- Before a call: intercept and block policy violations, e.g. refunds over $500, then redirect to escalation.
- After a call (`PostToolUse`): transform results before Claude reads them, e.g. convert Unix timestamps and ISO dates to one format.
- Hooks give deterministic guarantees; prompts give probabilistic compliance.

**Trap:** Using `PostToolUse` to stop an action. By then it has happened.

## 1.6 Decomposition strategies
| Work | Pattern |
|---|---|
| Predictable, known steps | Prompt chaining (fixed sequence) |
| Open-ended, next step depends on findings | Dynamic decomposition |
| Large code review | One pass per file, then a cross-file pass |
| "Add tests to a legacy codebase" | Map structure, find high-impact areas, prioritise, adapt |

**Trap:** A rigid plan for an investigation, or an adaptive agent for a fixed checklist.

## 1.7 Sessions
| Situation | Choose |
|---|---|
| Earlier context mostly still valid | `--resume <session-name>` |
| A few files changed since | Resume and name the changed files |
| Earlier tool results are stale | New session with a structured summary |
| Compare two approaches from one analysis | `fork_session` |

**Trap:** Resuming after large changes and trusting old file contents.
