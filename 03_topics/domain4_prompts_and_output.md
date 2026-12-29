# Domain 4: Prompt Engineering & Structured Output (20%)

## 4.1 Explicit criteria
- Weak: "Check that comments are accurate."
- Strong: "Flag a comment only when the behaviour it claims contradicts what the code does."
- State what to report (bugs, security) and what to skip (minor style, local patterns).
- Define each severity level with a code example.
- One noisy category damages trust in all of them. Turn it off temporarily while you fix its prompt.

**Trap:** "Be conservative" or "only report high-confidence issues". Neither improves precision reliably.

## 4.2 Few-shot prompting
- Use 2–4 targeted examples when instructions alone give inconsistent results.
- Choose **ambiguous** cases and show why one action beat the plausible alternative.
- Good for consistent format, fewer false positives, and varied document layouts.
- Good examples teach judgement that carries over to new cases.

**Trap:** Many easy examples. They add tokens and teach nothing about the boundary.

## 4.3 Structured output with tool_use
- Define a tool whose input schema is the output you want, then read the tool call's input.
- A strict schema removes **syntax** errors. It does not prevent **semantic** errors, such as totals that do not add up.

| Schema technique | Why |
|---|---|
| Nullable or optional field | Stops invention when the source lacks the value |
| Enum with `"other"` plus a detail field | Handles unexpected categories |
| Enum value `"unclear"` | Honest answer for ambiguous input |
| Format rules in the prompt | Normalises dates and currencies |

- Unknown document type with several schemas: `tool_choice` `any`. One must run first: force that tool.

**Trap:** Making a field required to "make Claude look harder". That encourages fabrication.

## 4.4 Validation and retry
- A retry needs three things: original document, failed extraction, **specific** error.
- Works for: wrong format, wrong structure, misplaced values.
- Does not work for: information missing from the source. Return null or send to a person.
- Extract `stated_total` and `calculated_total` and compare. Add `conflict_detected` for inconsistent sources.
- Record `detected_pattern` on findings to analyse which ones developers dismiss.

## 4.5 Message Batches API
- 50% cheaper, up to 24 hours, no latency guarantee.
- Good: overnight reports, weekly audits. Bad: anything a person waits on, such as pre-merge checks.
- No multi-turn tool calling within a request.
- Match results with `custom_id`. Resubmit only failures, changed where needed (e.g. chunk oversized files).
- Test the prompt on a sample before sending thousands.

**SLA arithmetic:** worst case = submission interval + 24h. For a 30-hour SLA, the interval can be at most 6 hours; 4-hour windows leave a 2-hour margin.

## 4.6 Multi-pass and independent review
- A session that wrote the code keeps its reasoning and questions itself less. Use a fresh instance.
- Large reviews: per-file passes, then an integration pass for cross-file data flow.
- Findings can carry confidence for routing, once calibrated (see 5.5).

**Traps:** A bigger context window for an attention problem. Majority voting that hides real but intermittent finds.
