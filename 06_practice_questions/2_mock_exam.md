# Mock exam: 60 questions, 120 minutes

Original questions, not real exam items. Answers are in `2_mock_exam_ANSWERS.md`.

**Do not open this before day 23.** No notes, one sitting.

## Customer support agent

**M1.** A refund is refused because the 30-day window has passed. Which response helps the agent most?

- **A.** A business error, not retryable, with a customer-friendly explanation
- **B.** A transient error, retryable, with the server's internal error code
- **C.** A successful result with a refunded amount of zero and no message
- **D.** A validation error, retryable, asking for a different order number

**M2.** A colleague sets the agent loop to stop after five iterations. Simple cases work, but complex ones end mid-investigation. What should you do?

- **A.** Raise the cap to ten iterations and monitor the failure rate
- **B.** Start a second loop automatically whenever the cap is hit
- **C.** Stop on end_turn and keep a high cap only as a safeguard
- **D.** Ask the agent to finish its work within five iterations

**M3.** The agent calls get_customer for 'Where is order #48213?'. Both tools have one-line descriptions. What is the best first step?

- **A.** Add a dozen order examples to the agent's system prompt
- **B.** Expand both descriptions with inputs, examples and boundaries
- **C.** Train a small classifier to route messages to the right tool
- **D.** Merge both tools into one that accepts any type of identifier

**M4.** In 3% of refunds, the agent skips identity verification, although the prompt says it is mandatory. What should you do?

- **A.** Add examples in which the agent verifies identity first
- **B.** Audit refunds weekly and reverse any that were unverified
- **C.** Move the verification rule to the top of the system prompt
- **D.** Block process_refund in code until verification has succeeded

**M5.** A search for 'J. Smith' returns three customers. What should the agent do?

- **A.** Ask for another identifier, such as an email or order number
- **B.** Choose the customer who has the most recent activity
- **C.** Choose the first match and confirm after the refund
- **D.** Escalate, because the customer cannot be identified

**M6.** A team wants the agent to handle unpredictable support requests. One engineer proposes a hard-coded tool sequence for every request. What is the main drawback?

- **A.** It prevents the agent from ever returning a final answer
- **B.** It requires more tool definitions than an agentic loop does
- **C.** It makes it impossible to apply hooks to any of the tool calls
- **D.** It cannot adapt the next step to what earlier results reveal

**M7.** A customer reports a late delivery, a duplicate charge and a wrong address in one message. What is the best handling?

- **A.** Split it into three issues, investigate with shared context, and reply once
- **B.** Handle whichever issue has the highest value and mention the others
- **C.** Resolve the first issue and ask the customer to open two more tickets
- **D.** Escalate at once, because messages with several issues are too complex

**M8.** Refunds above $500 need human approval. Which design guarantees it?

- **A.** A tool description stating that amounts above $500 are not allowed
- **B.** A hook that checks the amount before the call and redirects to escalation
- **C.** A PostToolUse hook that checks the amount and alerts a manager afterwards
- **D.** A system prompt rule with the $500 limit and several worked examples

**M9.** An agent handles clear requests well but misjudges ambiguous ones. You plan to add few-shot examples. Which set is best?

- **A.** Three ambiguous cases with the reason for each choice
- **B.** Fifteen random cases copied from last month's chat logs
- **C.** Three clear cases that show the ideal response format
- **D.** Fifteen clear cases that cover each of the tools once

**M10.** lookup_order finds no order for a valid ID format. What should the tool return?

- **A.** An error marked as permission so that it escalates
- **B.** A generic error saying that the lookup has failed
- **C.** An error marked transient so that the agent retries
- **D.** A successful result stating that no order matched

**M11.** A customer asks you to match a competitor's price. Policy covers price adjustments only for your own site. What should the agent do?

- **A.** Refuse, because the policy does not mention competitors
- **B.** Approve, because the policy allows price adjustments
- **C.** Escalate, because the policy does not cover this request
- **D.** Offer a partial discount as a reasonable compromise

**M12.** Each lookup_order call returns 45 fields, but only five matter for returns. Long chats run out of context. What is the best fix?

- **A.** Limit customers to asking about one order in each conversation
- **B.** Summarise the whole conversation after every single tool call
- **C.** Trim each result to the relevant fields before it enters context
- **D.** Instruct the agent to ignore the 40 fields that do not matter

## Code generation

**M13.** Developers often run /migrate without giving the required table name. Which frontmatter option helps?

- **A.** context: fork
- **B.** argument-hint
- **C.** allowed-tools
- **D.** paths

**M14.** Your root CLAUDE.md has grown to 900 lines on testing, APIs and deployment. What is the best way to organise it?

- **A.** Move it into each developer's home folder
- **B.** Turn every section into a slash command
- **C.** Split it into topic files in .claude/rules/
- **D.** Keep one file and add a table of contents

**M15.** Test files sit beside the code in 40 folders. All should follow the same conventions, applied automatically. What should you use?

- **A.** A testing section in the root CLAUDE.md
- **B.** A testing skill that developers can invoke
- **C.** A CLAUDE.md in each folder that has tests
- **D.** A rule file with paths set to **/*.test.*

**M16.** After analysing a codebase, you want to compare two refactoring strategies without mixing them. What should you use?

- **A.** /compact, to clear the first strategy before the second
- **B.** Two new sessions that each repeat the full analysis
- **C.** --resume, to run both strategies in the same session
- **D.** fork_session, to branch twice from the shared analysis

**M17.** You must replace a logging library used in 60 files, and there are two viable replacements. How should you start?

- **A.** In direct execution, switching to plan mode if needed
- **B.** In plan mode, to compare options and map the impact
- **C.** In direct execution, changing one file at a time
- **D.** In a CI job with -p, so that the work is unattended

**M18.** You want your own variant of the team's /deploy-notes skill without changing it for others. What should you do?

- **A.** Create a differently named skill in ~/.claude/skills/
- **B.** Add your preferences to the project's root CLAUDE.md
- **C.** Edit the team skill in .claude/skills/ on the main branch
- **D.** Create a skill with the same name in .claude/commands/

**M19.** Claude Code must never read files in secrets/. Which mechanism fits best?

- **A.** A skill that explains how secrets are handled
- **B.** A deny permission rule in the project's settings
- **C.** A path-specific rule that covers secrets/**/*
- **D.** A line in CLAUDE.md written in capital letters

**M20.** You are building a caching layer in a domain you do not know well. What is the best first step with Claude?

- **A.** Have Claude interview you about requirements and failure modes
- **B.** Give Claude a list of bugs to fix once the layer is finished
- **C.** Ask Claude to generate the whole layer and then review the code
- **D.** Ask Claude for three implementations and choose the shortest

**M21.** Claude Code follows your standards in some sessions but not others. What should you do first?

- **A.** Run /memory to see which files are loaded
- **B.** Reinstall Claude Code and clone the repo again
- **C.** Copy the standards into every prompt you send
- **D.** Run /compact to clear out the old context

**M22.** The formatter must run after every file edit, without exception. Which mechanism fits best?

- **A.** A /format command that the team can run
- **B.** An instruction in the root CLAUDE.md
- **C.** A permission rule that allows the formatter
- **D.** A hook that runs after file edits

## Multi-agent research

**M23.** The final report makes correct claims, but nobody can tell which source supports which claim. Search results included URLs. What is the best fix?

- **A.** Ask the synthesis agent to write longer, more detailed summaries
- **B.** Have the report agent search again for a source for each claim
- **C.** Add a list of all URLs at the end of the finished report
- **D.** Pass claim-source mappings through each step and preserve them

**M24.** A synthesis agent was given all 18 system tools. It now runs its own web searches and often picks the wrong tool. What should you do?

- **A.** Tell it in the prompt which tools to avoid
- **B.** Order the tools by how often they are used
- **C.** Limit it to the few tools that its role needs
- **D.** Give it a larger context window to work with

**M25.** The synthesis subagent writes generic text and ignores the search results. The coordinator's prompt to it says, 'Synthesise the findings from the search agent.' What is wrong?

- **A.** The findings themselves were not included in the prompt
- **B.** The prompt should list the exact steps for synthesising
- **C.** The synthesis subagent needs a higher output token limit
- **D.** The synthesis subagent needs web search tools of its own

**M26.** One of four research subagents fails after its own retries. Three succeeded. What should happen next?

- **A.** Stop the workflow and return an error message to the user
- **B.** Continue with the three and state the coverage gap in the report
- **C.** Restart all four subagents until every one of them succeeds
- **D.** Publish the report from the three without mentioning the failure

**M27.** A synthesis agent receives 30 findings and regularly omits those in the middle. What should you change?

- **A.** Repeat the full list of thirty findings twice in the prompt
- **B.** Sort the findings alphabetically so that they are easy to scan
- **C.** Put a key-findings summary first and use clear section headers
- **D.** Ask the agent to read the middle section with special care

**M28.** Three independent research subtasks run one after another, taking six minutes. How should the coordinator run them in parallel?

- **A.** Combine all three subtasks into one Task call
- **B.** Resume the same subagent session three times
- **C.** Issue all three Task calls in a single response
- **D.** Issue one Task call in each of three responses

**M29.** One source says 34% of firms use AI, another says 61%. The report calls this a contradiction, but the first survey is from 2023 and the second from 2026. What would prevent this?

- **A.** Require at least three sources for each claim in the report
- **B.** Require the synthesis agent to average differing figures
- **C.** Require publication or collection dates in subagent output
- **D.** Require subagents to return only the most recent source

**M30.** A report on 'renewable energy adoption' covers only solar and wind. Each subagent completed its task correctly. Where should you look first?

- **A.** The report subagent's length limit
- **B.** The coordinator's list of subtasks
- **C.** The synthesis subagent's instructions
- **D.** The search subagent's query wording

**M31.** First-draft reports often have thin sections. You want better coverage without re-running everything. Which design is best?

- **A.** The search agents double the number of articles that they return each time
- **B.** The coordinator checks for gaps, sends targeted follow-ups, then re-synthesises
- **C.** The coordinator always runs the entire pipeline twice and merges the reports
- **D.** The synthesis agent expands thin sections by using its general knowledge

**M32.** Two search subagents return mostly the same articles. What is the most effective change?

- **A.** Run them one after the other in place of in parallel
- **B.** Assign each one a distinct subtopic or source type
- **C.** Remove duplicate articles after synthesis is finished
- **D.** Give both of them a longer list of search keywords

## Developer productivity

**M33.** Edit fails because the target line appears six times in the file. What is the reliable fallback?

- **A.** Run Edit again with exactly the same text
- **B.** Use Grep to replace the matching line
- **C.** Read the file, then Write the corrected version
- **D.** Use Glob to find the correct occurrence

**M34.** The discovery phase of a long task fills the context with file listings before the real work begins. What should you use?

- **A.** A second CLAUDE.md that lists all the files
- **B.** Direct execution, which skips all discovery
- **C.** The Explore subagent, which returns a summary
- **D.** A higher --max-turns value for the session

**M35.** Which requirement is better handled by a prompt than by a hook?

- **A.** Log every shell command that the agent runs
- **B.** Never write to the production configuration folder
- **C.** Prefer concise explanations when summarising code
- **D.** Block any deployment outside the change window

**M36.** A session from three weeks ago holds tool results for modules that have since been rewritten. What is the most reliable way to continue?

- **A.** Fork the old session so that the original results are preserved
- **B.** Resume the session, because it holds the most detailed context
- **C.** Start a new session with a structured summary of what still holds
- **D.** Resume the session and tell the agent to ignore old information

**M37.** Your team needs a standard Jira integration. What should you consider first?

- **A.** An established community MCP server for Jira
- **B.** A skill that describes the Jira API in detail
- **C.** A custom MCP server written by your own team
- **D.** A Bash script that calls the Jira API directly

**M38.** You want to try an experimental MCP server without affecting your team. Where should you configure it?

- **A.** In the project's .mcp.json
- **B.** In ~/.claude.json
- **C.** In .claude/rules/mcp.md
- **D.** In the project's CLAUDE.md

**M39.** An agent investigates an intermittent production failure with an unknown cause. Which plan is best?

- **A.** Split the work evenly by file across several subagents
- **B.** Analyse every service in the system before forming a view
- **C.** Run a fixed checklist of twenty steps in strict order
- **D.** Generate the next subtask from what each step reveals

**M40.** Your custom loop runs a requested tool, then sends only the original user question to the API again. The agent requests the same tool forever. What is missing?

- **A.** A tool_choice setting of any so that the agent picks another tool
- **B.** The assistant's tool request and its matching tool result in the history
- **C.** A larger max_tokens value so that the agent can finish its answer
- **D.** A system prompt line telling the agent not to repeat tool calls

**M41.** An agent makes dozens of exploratory calls to learn which database tables exist. What is the best improvement?

- **A.** Allow the agent to make more tool calls per task
- **B.** Add one separate MCP tool for each database table
- **C.** Tell the agent to guess likely table names first
- **D.** Expose the schema catalogue as an MCP resource

**M42.** Tool descriptions are clear, yet the agent uses search_tickets for almost everything. The system prompt says, 'Always search thoroughly before answering.' What is the likely cause?

- **A.** The agent has reached the limit on its number of tool calls
- **B.** The prompt's wording is steering the agent toward the search tool
- **C.** The search tool's description is too short to be understood
- **D.** The other tools are missing the isError flag in their results

**M43.** A multi-agent exploration crashes after three hours. You want future runs to resume cheaply. What is the best design?

- **A.** The coordinator reruns every agent with a shorter time limit
- **B.** The coordinator asks each agent to remember its last position
- **C.** Agents keep all of their state in the coordinator's conversation
- **D.** Agents save state to known files, and the coordinator loads a manifest

**M44.** One analyze_document tool extracts data, summarises and verifies claims. Results are inconsistent. What is the best redesign?

- **A.** Split it into three tools, each with a defined input and output
- **B.** Lengthen the description to cover all three uses in more detail
- **C.** Force the tool with tool_choice so that it is always selected
- **D.** Add a free-text 'mode' field that the agent can fill in as it likes

## Claude Code in CI

**M45.** An unattended nightly run once looped for hours and cost far more than expected. Which change addresses this directly?

- **A.** Set --max-turns and --max-budget-usd on the run
- **B.** Add 'finish quickly and cheaply' to the prompt
- **C.** Use --system-prompt to replace the default prompt
- **D.** Put a cost guideline in the project's REVIEW.md

**M46.** Per-file reviews now catch local bugs but miss a type changed in one file and misused in another. What should you add?

- **A.** A separate pass that examines data flow across files
- **B.** A rule that every pull request must change only one file
- **C.** A second per-file pass that uses the same instructions
- **D.** A longer prompt for each of the existing per-file passes

**M47.** Every pull request gets the same three checks: security, performance, documentation. Which pattern fits?

- **A.** A fixed prompt chain with one focused step per check
- **B.** An adaptive agent that decides which checks to invent
- **C.** One prompt that covers all of the checks at the same time
- **D.** A coordinator that creates new subtasks after each finding

**M48.** A single review of a 20-file pull request is detailed for early files and superficial for later ones. What is the best fix?

- **A.** Switch to a model that has a larger context window
- **B.** Run the full review three times and keep common findings
- **C.** Ask for an equally detailed review of all twenty files
- **D.** Review each file separately, then run a cross-file pass

**M49.** The same kind of bug is marked 'critical' in one review and 'minor' in the next. What is the most effective fix?

- **A.** Remove severity levels and list all findings together
- **B.** Average the severity ratings from three separate runs
- **C.** Ask Claude to be consistent when it assigns severities
- **D.** Define each severity level with a concrete code example

**M50.** Security findings are accurate, but style findings are wrong 70% of the time, and developers now ignore everything. What is the best immediate step?

- **A.** Merge style and security findings into one severity list
- **B.** Require two approvals before a finding can be dismissed
- **C.** Turn off style findings while you improve that prompt
- **D.** Tell developers to pay attention to security findings

**M51.** Your pipeline must post review findings as inline comments through a script. Which setup is best?

- **A.** claude --batch with --output-format json and a prompt
- **B.** claude -p with a prompt that asks for tidy bullet points
- **C.** claude -p with --output-format json and --json-schema
- **D.** claude without flags, with its output saved to a text file

## Data extraction

**M52.** Some invoices have no tax ID, and the model invents plausible ones. tax_id is a required string. What should you change?

- **A.** Add an instruction never to invent any information
- **B.** Make tax_id nullable and say when to return null
- **C.** Validate that tax_id has the correct number of digits
- **D.** Ask the model for its confidence in the tax_id value

**M53.** An extraction fails because dates are in the wrong format. What should the retry request contain?

- **A.** The specific error and the schema, without the document
- **B.** The document and the original prompt, sent unchanged
- **C.** The failed output and a request to correct the mistakes
- **D.** The document, the failed output and the specific error

**M54.** In a batch of 1,000 documents, 14 fail because they exceed the context limit. What should you do?

- **A.** Resubmit the 14 documents unchanged in a later batch
- **B.** Process all 1,000 again through the real-time API
- **C.** Find the 14 by custom_id, chunk them and resubmit only those
- **D.** Resubmit all 1,000 documents with a shorter system prompt

**M55.** Results are due within 30 hours of a document's arrival. Batches can take up to 24 hours. Which submission schedule meets this with some margin?

- **A.** Every 4 hours
- **B.** Every 8 hours
- **C.** Every 12 hours
- **D.** Every 24 hours

**M56.** You automated all high-confidence extractions. How should you detect new kinds of error in them?

- **A.** Raise the confidence threshold by a little each month
- **B.** Review only the extractions with low confidence scores
- **C.** Wait for reports of errors from the downstream teams
- **D.** Review a stratified random sample of them regularly

**M57.** extract_metadata must always run before any enrichment tool. How should you guarantee the first call?

- **A.** Set tool_choice to any in the first request, then continue normally
- **B.** Force extract_metadata in the first request, then continue normally
- **C.** Force extract_metadata in every request until the work is finished
- **D.** List extract_metadata first in the tool array on every request

**M58.** You want to catch invoices whose line items do not match the printed total. Which design is best?

- **A.** Make the total a required number and trust the schema validation
- **B.** Extract the stated total, calculate the sum and flag any difference
- **C.** Extract only the stated total and leave out the line items
- **D.** Ask the model to confirm that the total it extracted looks right

**M59.** Extraction works on papers with bibliographies but returns null for papers with inline citations. The data is present. What should you add?

- **A.** A retry that repeats the same request up to five times
- **B.** A larger model with a much longer context window
- **C.** A rule that citation fields must never contain null
- **D.** Examples showing correct extraction from both layouts

**M60.** Your category enum has five values, but new kinds of document keep appearing and are forced into the wrong one. What is the best schema change?

- **A.** Add 'other' with a field for describing the category
- **B.** Replace the enum with an unrestricted text field
- **C.** Add every category that you can imagine to the enum
- **D.** Make the category field optional and leave it as it is

