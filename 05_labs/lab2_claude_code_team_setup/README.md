# Lab 2: Claude Code team setup (6 hours over two days)

Matches exercise 2 in the official guide. Work in a throwaway repository. `example/` holds reference files to compare with **after** you write your own. (`.claude` is a hidden folder; turn on hidden files to see it.)

- [ ] **1. Project CLAUDE.md.** Test command, standards, one `@import`. Run `/memory` to confirm it loaded.
- [ ] **2. Hierarchy.** Put a harmless preference in `~/.claude/CLAUDE.md`. Would a teammate who clones the repo get it?
- [ ] **3. Path rules.** One rule for `src/api/**/*`, one for `**/*.test.*`. Edit a matching and a non-matching file and compare.
- [ ] **4. Enforcement.** Deny reading `.env` in `.claude/settings.json`. Add a hook that runs after each edit. Confirm both work.
- [ ] **5. Skill and command.** A skill with `context: fork`, `allowed-tools` and `argument-hint`; a `/review` command. Check the skill's verbose output stays out of the main chat, and whether an unlisted tool is really blocked (see the note in task 3.2).
- [ ] **6. MCP.** A shared server in `.mcp.json` using `${VAR}`, and a personal one in `~/.claude.json`. Confirm both are available.
- [ ] **7. Plan mode and CI.** Try a one-line fix directly and a multi-file change in plan mode. Then run:

      claude -p "Review the last commit for bugs and security issues" \
        --output-format json --json-schema "$(cat findings.schema.json)" \
        --max-turns 10 --max-budget-usd 1

  This uses your plan or API credit. Lower `--max-turns` to 1 and see how the run ends.

**Explain aloud:** For each requirement, CLAUDE.md, permission rule or hook? (a) Prefer early returns. (b) Never read `.env`. (c) Format after every edit.
