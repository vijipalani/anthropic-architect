# Domain 3: Claude Code Configuration & Workflows (20%)

## 3.1 CLAUDE.md, permission rules and hooks *(expanded in v1.2)*
| Level | Location | Shared? |
|---|---|---|
| User | `~/.claude/CLAUDE.md` | No |
| Project | `CLAUDE.md` or `.claude/CLAUDE.md` | Yes, through git |
| Directory | `CLAUDE.md` in a subdirectory | Yes, applies to that area |

- `@path/to/file` imports keep files modular.
- `.claude/rules/` holds topic files such as `testing.md` instead of one huge file.
- `/memory` shows which files are loaded. Start there when behaviour differs between people.

**Choose the mechanism**
| The requirement is a... | Use | Example |
|---|---|---|
| Preference | CLAUDE.md | "Prefer small functions" |
| Prohibition | Permission rule (deny) | Never read `.env` |
| Action that must run every time | Hook | Format after every edit |

**Trap:** New teammate does not get the standards. They are probably in someone's user-level file.

## 3.2 Commands and skills
- Team commands: `.claude/commands/`. Personal: `~/.claude/commands/`.
- Team skills: `.claude/skills/<name>/SKILL.md`. Personal: `~/.claude/skills/`, using a different name so you do not affect teammates.

| Frontmatter | Purpose |
|---|---|
| `context: fork` | Run in an isolated subagent so verbose output stays out of the main chat |
| `allowed-tools` | Tool access during the skill (see note below) |
| `argument-hint` | Show which parameters are expected |

- Skill = on demand for a task. CLAUDE.md = always loaded.
- **Guide and product differ here.** The exam guide says `allowed-tools` *restricts* tools during a skill. The current docs say it *pre-approves* them without restricting anything, and that `disallowed-tools` blocks them. Answer the exam from the guide; build real projects from the docs.

## 3.3 Path-specific rules

    ---
    paths: ["**/*.test.tsx"]
    ---
    Use React Testing Library. One behaviour per test.

- Loads only when working with matching files, which saves context.
- Best for file types spread across many directories. A directory CLAUDE.md suits one self-contained area.

**Trap:** Putting everything in the root file and hoping Claude infers which part applies.

## 3.4 Plan mode or direct execution
| Plan mode | Direct execution |
|---|---|
| Many files, architecture, several valid approaches | One clear, well-scoped change |
| Monolith to services, 45-file migration | Bug with a clear stack trace |

- They combine: plan first, then execute directly.
- The **Explore subagent** does noisy discovery and returns a summary.

**Trap:** "Start directly and switch if it gets complex" when the question already says it is complex.

## 3.5 Iterative refinement
- Prose interpreted inconsistently? Give 2–3 input/output examples.
- Write tests first, then share failures.
- Unfamiliar domain? Have Claude interview you before building.
- Interacting problems: one detailed message. Independent problems: one at a time.

## 3.6 CI/CD *(expanded in v1.2)*
| Flag or file | Purpose |
|---|---|
| `-p` / `--print` | Non-interactive. Without it a pipeline can hang |
| `--output-format json` with `--json-schema` | Structured findings a script can post |
| `--max-turns` | Cap the number of agentic turns |
| `--max-budget-usd` | Cap spend for the run |
| `--append-system-prompt` | Add to the default system prompt |
| `--system-prompt` | Replace the default system prompt |
| `CLAUDE.md` | Project context, including for CI runs |
| `REVIEW.md` | Instructions for code review only |

- Review in a separate session from the one that wrote the code.
- On re-runs, include earlier findings and ask only for new or unresolved ones.
- Provide existing tests so generation does not duplicate them.

**Trap:** Invented options such as `--batch` or `CLAUDE_HEADLESS`.
