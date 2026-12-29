# 30-day plan (revised for an experienced Claude Code user)

About 60 hours in total: roughly 1–2.5 hours on weekdays and 2.5–3.5 on weekends. Task numbers match the headings in `03_topics`.

**If you fall behind,** use the next weekend to catch up and protect the labs and the mock exam. Drop optional courses first.

## What changed, and why

Revised 28 Dec 2026 for someone with a year or more of Claude Code CLI use. The first version is in `30_day_plan_original.md`.

| Area | Change |
|---|---|
| Domain 3 (20%) | Tested on day 2, then only the gaps are studied. The Claude Code in Action course is dropped |
| Tasks 2.5 and 5.4 | Skim only: built-in tools and large codebases are everyday CLI work |
| Lab 2 | One session instead of two. Skip steps 1–2 if you already use CLAUDE.md at both levels |
| Domains 1, 2, 4 and 5 | Still studied properly. They cover agent loops, the API, schemas and error design, which CLI use does not teach |
| Day 13 | New: take Lab 1 live against the real API |

**Watch for this:** experienced users lose marks by answering from habit. Answer from the exam guide's wording, even where the product now differs (see `allowed-tools` in task 3.2 and `Task` in `3_resources.md`).

## Week 1: Orientation and Domain 1 (27%)

| Done | Day | Date | Work | Time |
|---|---|---|---|---|
| [ ] | 1 | Tue 29 Dec | Read START_HERE and `01_preparation`. Sign in to the Partner Academy with your business email. Read the official guide, sections 1–6 | 2h |
| [ ] | 2 | Wed 30 Dec | Set up tools. Complete the self-assessment. **CLI test-out:** Domain 3 drill (in `06_practice_questions`, run `python quiz.py --domain 3`), without reading the notes first. Log every miss or guess | 1.5h |
| [ ] | 3 | Thu 31 Dec | Skim `04_scenarios`. Tasks 1.1 and 1.2. Start the Building with the Claude API course (tool use parts) | 1.5h |
| [ ] | 4 | Fri 1 Jan | Tasks 1.3 and 1.4. Look at available exam dates | 1.5h |
| [ ] | 5 | Sat 2 Jan | Tasks 1.5, 1.6, 1.7. Continue the API course | 3h |
| [ ] | 6 | Sun 3 Jan | Lab 1: support agent, all steps | 3h |
| [ ] | 7 | Mon 4 Jan | Domain 1 drill. Fill in the mistake log. Re-read what you missed | 1.5h |

**After the day 2 test-out:** six questions is a small sample, so also explain tasks 3.1–3.6 aloud. Any task you miss or cannot explain gets full study on days 11–12. If you miss three or more, use days 11–13 of the original plan instead.

## Week 2: Domain 2 (18%) and Domain 3 gaps (20%)

| Done | Day | Date | Work | Time |
|---|---|---|---|---|
| [ ] | 8 | Tue 5 Jan | Tasks 2.1 and 2.2. Introduction to MCP course | 2h |
| [ ] | 9 | Wed 6 Jan | Tasks 2.3 and 2.4. Skim 2.5 | 1.5h |
| [ ] | 10 | Thu 7 Jan | Domain 2 drill. Improve Lab 1's tool descriptions | 1.5h |
| [ ] | 11 | Fri 8 Jan | Domain 3 gaps: read all the notes once, then focus on your day 2 misses, 3.1 (preference, permission rule or hook), 3.3 (path rules) and 3.6 (CI flags, `REVIEW.md`) | 1.5h |
| [ ] | 12 | Sat 9 Jan | Lab 2, steps 3–7. Spend longest on anything you have not used at work: `context: fork`, hooks, `--json-schema` | 3h |
| [ ] | 13 | Sun 10 Jan | Lab 1 go live: replace the scripted model with real API calls (needs an API key, billed separately). No key? Rewrite the Lab 1 agent loop from memory | 2.5h |
| [ ] | 14 | Mon 11 Jan | Repeat the Domain 3 drill and explain each answer aloud. Review the mistake log | 1h |

## Week 3: Domain 4 (20%) and Domain 5 (15%)

| Done | Day | Date | Work | Time |
|---|---|---|---|---|
| [ ] | 15 | Tue 12 Jan | Tasks 4.1 and 4.2 | 1.5h |
| [ ] | 16 | Wed 13 Jan | Tasks 4.3 and 4.4: `tool_use` schemas, `tool_choice`, retries | 1.5h |
| [ ] | 17 | Thu 14 Jan | Tasks 4.5 and 4.6, then Domain 4 drill | 1.5h |
| [ ] | 18 | Fri 15 Jan | Tasks 5.1 and 5.2. Book the exam if on track | 1.5h |
| [ ] | 19 | Sat 16 Jan | Lab 3: extraction pipeline. Go live if you have an API key | 3h |
| [ ] | 20 | Sun 17 Jan | Tasks 5.3, 5.5, 5.6. Skim 5.4. Lab 4: research agents | 3.5h |
| [ ] | 21 | Mon 18 Jan | Domain 5 drill. Review the mistake log | 1.5h |

## Week 4: Test, repair, repeat

| Done | Day | Date | Work | Time |
|---|---|---|---|---|
| [ ] | 22 | Tue 19 Jan | Repeat the self-assessment. List your weakest five tasks | 1h |
| [ ] | 23 | Wed 20 Jan | **Mock exam**: 60 questions, 120 minutes, no notes | 2.5h |
| [ ] | 24 | Thu 21 Jan | Review every mock answer, including correct ones | 2h |
| [ ] | 25 | Fri 22 Jan | Repair weakest domain: notes, docs, redo its lab | 2h |
| [ ] | 26 | Sat 23 Jan | Re-read the official guide in full. Work its 12 sample questions | 3h |
| [ ] | 27 | Sun 24 Jan | A second timed mock from an independent site in `3_resources.md` | 3h |
| [ ] | 28 | Mon 25 Jan | Repair weakest five tasks again. Make the go/no-go decision below | 1.5h |

## Final two days

| Done | Day | Date | Work | Time |
|---|---|---|---|---|
| [ ] | 29 | Tue 26 Jan | Cheat sheet and mistake log only. Run Pearson's system test. Stop early | 1h |
| [ ] | 30 | Wed 27 Jan | **Exam day.** Follow `07_exam_week/exam_day_checklist.md` | 2.5h |

## Go/no-go decision (day 28)

These thresholds are a study rule of thumb, not Anthropic's scoring.

| Signal | Go | Move the date |
|---|---|---|
| First attempt at an unseen mock | 80% or more | Below 70% |
| Weakest domain | 65% or more | Below 50% |
| Labs | You can explain all four from memory | Two or more not done |

In between? Moving the date is usually cheaper than failing: a fail costs another US$125 and at least 14 days. Online appointments can be moved up to 1 hour before.
