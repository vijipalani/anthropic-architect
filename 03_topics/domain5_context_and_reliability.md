# Domain 5: Context Management & Reliability (15%)

## 5.1 Long conversations *(expanded in v1.2)*
- Summaries blur amounts, dates and promises. Keep them in a **case facts** block sent with every request, outside the summary.
- **Lost in the middle:** put key findings first and use clear section headers.
- Trim tool results before they enter context: keep 5 useful fields, not 40.
- The API holds no conversation state here: send the history needed for coherence.
- A **sliding window** keeps recent turns and drops old ones. It limits size but loses early facts, so pair it with case facts.
- Tool definitions use context on every request, even when unused. Fewer tools helps selection and space.

**Trap:** Summarising harder when the problem is lost numbers.

## 5.2 Escalation and ambiguity
| Situation | Do |
|---|---|
| Customer explicitly asks for a person | Escalate immediately |
| Customer frustrated, issue is simple | Acknowledge, offer to fix, escalate if they ask again |
| Policy silent or ambiguous | Escalate |
| No meaningful progress | Escalate |
| Several customers match | Ask for another identifier |
| Complex but covered by policy | Resolve |

Put these criteria in the system prompt with few-shot examples.

**Traps:** Sentiment scores or self-rated confidence as triggers. Choosing the "most likely" customer.

## 5.3 Error propagation
Return to the coordinator: failure type, what was attempted, partial results, alternatives.

| Anti-pattern | Harm |
|---|---|
| Empty result marked as success | Hides the gap |
| Generic "search unavailable" | Coordinator cannot decide |
| One failure ends the workflow | Throws away good work |

Continue with partial results and annotate coverage gaps in the final report.

## 5.4 Large codebases
- Warning sign: Claude mentions "typical patterns" instead of the classes it found earlier.
- **Scratchpad file:** record findings, re-read them later.
- **Subagents:** contain noisy searches; the main agent keeps the overview.
- Summarise each phase before starting the next.
- **Crash recovery:** agents export state to a known location; the coordinator loads a manifest on resume.
- `/compact` frees context during long sessions.

## 5.5 Human review and calibration
- 97% overall can hide 70% on one document type. Segment by **type and field** before automating.
- Calibrate field-level confidence against a **labelled validation set**, then set thresholds.
- Keep taking **stratified random samples** of high-confidence output to measure errors and find new ones.
- Send low-confidence and contradictory cases to people first.

**Trap:** Only reviewing low-confidence items. You never learn how often "confident" is wrong.

## 5.6 Provenance and uncertainty
- Carry claim, excerpt, source and date through every step. Attribution is lost when summaries drop the mapping.
- Credible sources disagree? Keep both values with attribution. Do not average or pick.
- Include dates: 2023 and 2026 figures may be a trend, not a conflict.
- Separate well-established from contested findings.
- Match format to content: financial data in tables, news in prose, technical findings in lists.
