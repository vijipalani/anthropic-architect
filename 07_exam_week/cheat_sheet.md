# One-page cheat sheet

Study aid only. The exam is closed book.

**Loop:** `tool_use` = continue · `end_turn` = stop · cap = safety net
**Subagents:** isolated context · `allowedTools` includes `Task` · parallel = several calls in one response
**Guarantee:** hook or gate · **Guidance:** prompt
**Block:** before the call · **Normalise:** PostToolUse
**Session:** valid = resume · stale = fresh with summary · compare = fork

**Wrong tool:** fix description · **Too many tools:** 4–5 per role
**tool_choice:** auto = may · any = must, chooses · tool = must, named
**Errors:** transient = retry · validation = fix input · business/permission = do not retry
**Empty result is success, not failure**
**MCP:** team `.mcp.json` · personal `~/.claude.json` · secrets `${VAR}` · resource = catalogue, tool = action
**Grep** = content · **Glob** = names · **Edit** not unique = Read + Write

**Preference** CLAUDE.md · **Prohibition** permission rule · **Every time** hook
**Scattered files:** `.claude/rules/` with `paths` · **Which files loaded?** `/memory`
**Skill:** `context: fork` · `allowed-tools` · `argument-hint`
**CI:** `-p` · `--output-format json` · `--json-schema` · `--max-turns` · `--max-budget-usd` · `REVIEW.md`
**System prompt:** `--append-system-prompt` adds · `--system-prompt` replaces

**Precision:** explicit criteria, not "be conservative"
**Few-shot:** 2–4 ambiguous cases with reasons
**Schema:** fixes syntax, not meaning · nullable prevents invention · `other` + detail
**Retry:** document + failed output + exact error · useless if source lacks the data
**Batch:** 50% off · up to 24h · no SLA · `custom_id` · worst case = interval + 24h
**Review:** fresh instance · per file, then integration

**Facts block** outside the summary · key findings first · trim tool output
**Escalate:** asked for a person · policy gap · no progress. Not: sentiment, self-rated confidence
**Many matches:** ask for another identifier
**Accuracy:** by type and field · stratified samples · labelled set
**Conflicts:** keep both, with source and date
