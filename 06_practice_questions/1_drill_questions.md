# Drill questions: 30, one per task statement

Original questions, not real exam items. Answers are in `1_drill_questions_ANSWERS.md`.

## Domain 1

**D1.** Your agent sometimes stops before finishing. Its loop ends whenever a response contains text. Logs show responses with a short comment followed by a lookup_order request. What should you change?

- **A.** Tell the agent never to write text before it calls a tool
- **B.** Continue while stop_reason is tool_use and finish on end_turn
- **C.** End the loop when the text contains a phrase such as 'resolved'
- **D.** Run a fixed ten iterations before returning the final text

**D2.** Every query, including 'When was this company founded?', runs all four subagents and takes three minutes. Quality is fine. What is the best improvement?

- **A.** Let subagents call one another directly and leave the coordinator out
- **B.** Have the coordinator assess the query and invoke only the subagents it needs
- **C.** Cache the final report for each query so repeats return immediately
- **D.** Give every subagent a shorter system prompt so the pipeline finishes sooner

**D3.** A coordinator is meant to delegate, but it always does the research itself and never starts a subagent. The AgentDefinitions are correct. What should you check first?

- **A.** Whether the subagents share a session with the coordinator
- **B.** Whether the coordinator's max_tokens value is high enough
- **C.** Whether each subagent's allowedTools includes Task
- **D.** Whether the coordinator's allowedTools includes Task

**D4.** Human agents say escalated cases arrive with only 'Customer needs help'. They cannot see the chat. What should the agent send?

- **A.** A link to the internal logs of every tool call in the session
- **B.** Customer ID, root cause, amount involved and recommended action
- **C.** A sentiment score with a priority level for the support queue
- **D.** The customer's last message, copied word for word into the ticket

**D5.** Three MCP tools return dates as Unix timestamps, ISO 8601 and 'DD/MM/YY'. The agent miscalculates return windows. What is the most reliable fix?

- **A.** Add few-shot examples of date conversion
- **B.** Ask the agent to double-check its date arithmetic
- **C.** List all three formats in the system prompt
- **D.** Convert dates to one format in a PostToolUse hook

**D6.** You ask an agent to add comprehensive tests to a large, undocumented legacy codebase. Which approach fits best?

- **A.** Map the structure, rank high-impact areas, then adapt the plan as dependencies appear
- **B.** Write tests for every file in alphabetical order so that nothing is missed
- **C.** Fix a complete list of subtasks up front and follow it without changes
- **D.** Generate all tests in a single pass so that the style stays consistent

**D7.** Yesterday you had a named session analyse 60 files. Overnight, two of them changed. How should you continue?

- **A.** Start a new session and analyse all 60 files again
- **B.** Resume the session and say which two files changed
- **C.** Resume the session and carry on without comment
- **D.** Fork the session twice, once for each changed file

## Domain 2

**D8.** An agent confuses analyze_content (web pages) with analyze_document (uploaded files). Their descriptions are nearly identical. What is the best fix?

- **A.** Rename the web tool extract_web_results and write a distinct description for each
- **B.** Give the agent more examples of web pages and uploaded files
- **C.** Set tool_choice to any so that the agent always calls one of them
- **D.** Tell the agent in the system prompt to think carefully before choosing

**D9.** process_refund returns 'Operation failed' for both timeouts and policy violations. The agent retries policy violations five times. What should change?

- **A.** Tell the agent in its prompt that refunds usually fail for policy reasons
- **B.** Return an error category, a retryable flag and a clear message
- **C.** Limit every tool in the system to a single automatic retry
- **D.** Return an empty result whenever a refund cannot be processed

**D10.** An extraction service has separate schemas for invoices, receipts and contracts, and the type is unknown in advance. Sometimes Claude replies in prose. Which setting fixes this?

- **A.** tool_choice any
- **B.** tool_choice forcing the invoice tool
- **C.** tool_choice auto
- **D.** No tool_choice, with a firmer prompt

**D11.** Your whole team needs the same MCP server, which uses a personal access token. How should you configure it?

- **A.** In ~/.claude.json, copied by hand to each developer's machine
- **B.** In .mcp.json, with one shared token committed for the team
- **C.** In CLAUDE.md, with setup instructions and the token included
- **D.** In .mcp.json, with the token read from an environment variable

**D12.** You need every file that calls calculateTax(). Which built-in tool should come first?

- **A.** Read each file in src/
- **B.** Glob for **/calculateTax*
- **C.** Grep for calculateTax
- **D.** Edit with calculateTax as the anchor

## Domain 3

**D13.** A new developer clones the repo, but Claude Code ignores the team's conventions for them. It works for the developer who wrote them. What is the likely cause?

- **A.** The conventions are in the repository's root CLAUDE.md
- **B.** The conventions are split across files in .claude/rules/
- **C.** The conventions are in the author's ~/.claude/CLAUDE.md
- **D.** The new developer has not yet used plan mode in the repo

**D14.** A codebase-analysis skill prints thousands of lines, and the main conversation loses focus afterwards. What should you change?

- **A.** Move the skill's instructions into CLAUDE.md
- **B.** Copy the skill into ~/.claude/skills/ for each user
- **C.** Add context: fork to the skill's frontmatter
- **D.** Add an argument-hint to the skill's frontmatter

**D15.** Terraform files live in eight folders across a monorepo, and all need the same conventions. What is the most maintainable approach?

- **A.** A CLAUDE.md with the conventions in each of the eight folders
- **B.** A Terraform section in the root CLAUDE.md that loads every time
- **C.** A Terraform skill that developers invoke before they start editing
- **D.** One rule in .claude/rules/ with a paths pattern for Terraform files

**D16.** A stack trace points to a missing null check on one line of one function. How should you proceed?

- **A.** Use direct execution to make the fix
- **B.** Use plan mode to explore the architecture
- **C.** Use fork_session to compare two approaches
- **D.** Use the Explore subagent to map the module

**D17.** You have described a data transformation three times in prose, and Claude interprets it differently each time. What should you try next?

- **A.** Ask Claude to be more careful and consistent
- **B.** Start a new session and repeat the description
- **C.** Rewrite the same description in much more detail
- **D.** Give two or three concrete input and output examples

**D18.** Each new commit triggers a full review that posts the same comments again. What is the best fix?

- **A.** Delete all earlier comments before each review is posted
- **B.** Review only the first commit of every pull request
- **C.** Include earlier findings and ask only for new or unresolved issues
- **D.** Lower --max-turns so that fewer comments are generated

## Domain 4

**D19.** Developers say most review comments are noise. The prompt says 'Be conservative and report only high-confidence issues.' What is the best change?

- **A.** Define which issue types to report and which to skip
- **B.** Run the same prompt twice and post only the longer review
- **C.** Ask for a 1–10 confidence score and hide anything below 8
- **D.** Raise the wording to 'report only very high-confidence issues'

**D20.** Detailed instructions still produce findings in inconsistent formats, and some lack a suggested fix. What is most effective?

- **A.** Add a line in capitals saying the format is mandatory
- **B.** Add a few examples showing location, issue, severity and fix
- **C.** Increase max_tokens so that there is room for every field
- **D.** Move the instructions from the system prompt to the user turn

**D21.** With a strict JSON schema through tool_use, which problem can still occur?

- **A.** A missing closing bracket in the returned JSON
- **B.** A reply in which the JSON is wrapped in prose
- **C.** Line items that do not add up to the stated total
- **D.** A text value where the schema requires a number

**D22.** Extraction of contract_end_date fails validation after three retries. The document says 'end date as per master agreement', which was not supplied. What should you do?

- **A.** Estimate the date from the contract's start date
- **B.** Retry with a stronger instruction to find the date
- **C.** Retry with the validation error added to the prompt
- **D.** Stop retrying, return null and flag the record for review

**D23.** Which workload suits the Message Batches API best?

- **A.** An agent that calls tools over several turns
- **B.** A chat assistant that answers customers
- **C.** A security check that blocks each merge
- **D.** A weekly audit of 5,000 old support tickets

**D24.** Claude writes a feature and then reviews it in the same session, finding nothing. A colleague finds two bugs. What is the best process change?

- **A.** Have the same session review its code three times
- **B.** Review with a separate instance that has not seen the reasoning
- **C.** Turn on extended thinking for the same-session review
- **D.** Ask the same session to review its code more critically

## Domain 5

**D25.** After 40 turns with summarisation, the agent says 'a recent refund' instead of '$84.50 on 3 March'. What is the best fix?

- **A.** Tell the summariser to write in a more formal, precise style
- **B.** Ask the customer to repeat important details every ten turns
- **C.** Keep exact amounts and dates in a facts block sent with each request
- **D.** Summarise more often so that each summary covers fewer turns

**D26.** A customer writes, 'I want to speak to a person.' The issue looks simple. What should the agent do?

- **A.** Check their sentiment score before deciding
- **B.** Transfer them to a person immediately
- **C.** Solve the issue first, then offer a transfer
- **D.** Ask why they would like to speak to a person

**D27.** A search subagent times out and returns an empty list marked successful. The final report says no research exists. What was the design error?

- **A.** The failure was reported as a valid empty result
- **B.** The search subagent should never have retried at all
- **C.** The coordinator should have stopped the whole workflow
- **D.** The report agent should have guessed at missing findings

**D28.** Two hours into exploring a codebase, the agent describes 'typical service patterns' instead of the classes it found earlier. What would have helped most?

- **A.** A scratchpad file of key findings that it re-reads
- **B.** A larger max_tokens value for every response
- **C.** Reading every file at the start of the session
- **D.** Asking it to remember the class names carefully

**D29.** Extraction is 97% accurate overall. Before removing human review, what should you check?

- **A.** Accuracy for each document type and field
- **B.** Accuracy on the documents processed most recently
- **C.** Whether a newer model raises the overall figure
- **D.** The average confidence score across all documents

**D30.** Two credible reports give market growth as 12% and 18%. What should the synthesis agent do?

- **A.** Report 15%, the average of the two figures
- **B.** Report the figure from the better-known publisher
- **C.** Report both figures with their sources and dates
- **D.** Leave growth out because the sources disagree

