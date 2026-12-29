# Domain 2: Tool Design & MCP Integration (18%)

## 2.1 Tool interfaces
**Know**
- The description is the main thing Claude uses to pick a tool.
- A good description covers purpose, input format, example queries, edge cases, output, and **when to use a similar tool instead**.
- Overlap fixes: rename (`analyze_content` to `extract_web_results`) or split a generic tool into focused ones.
- System prompt keywords can pull Claude toward a tool even when descriptions are good.

**Example**

    lookup_order: Retrieves one order by order number (format #12345).
    Use for status, delivery and item questions about a specific order.
    Do NOT use to find a person; use get_customer with an email or phone.
    Returns status, items, total, dates. No match returns found=false.

**Trap:** Adding few-shot examples or a router before fixing two-word descriptions.

## 2.2 Structured errors
| Category | Example | Retry? | Agent should |
|---|---|---|---|
| Transient | Timeout, service down | Yes | Retry, then report |
| Validation | Wrong ID format | Not unchanged | Correct the input |
| Business | Refund over policy limit | No | Explain or escalate |
| Permission | Not authorised | No | Escalate |

- Set MCP `isError` and include `errorCategory`, `isRetryable` and a readable message.
- **An empty result is not an error.** "No orders found" is a successful query.
- Subagents recover from transient errors locally, then pass on only what they could not fix, with partial results.

**Trap:** A generic "Operation failed" leaves Claude unable to choose a recovery.

## 2.3 Tool distribution and tool_choice
- Around 4–5 relevant tools per agent selects better than 18.
- Tools outside an agent's role get misused. Restrict by role.
- A narrow cross-role tool is fine for a frequent need, e.g. `verify_fact` for a synthesis agent. Complex cases still go through the coordinator.
- Constrain generic tools: `load_document` that validates URLs instead of `fetch_url`.

| `tool_choice` | Effect | Use when |
|---|---|---|
| `{"type":"auto"}` | May call a tool or reply in text | Normal conversation |
| `{"type":"any"}` | Must call some tool | Output must be structured but the type is unknown |
| `{"type":"tool","name":"x"}` | Must call `x` | One step must run first |

**Trap:** Leaving a forced tool on for later turns. Force it for the first call, then continue normally.

## 2.4 MCP servers
| | Project | User |
|---|---|---|
| File | `.mcp.json` in the repository | `~/.claude.json` |
| For | Shared team tools | Personal or experimental servers |

- Keep secrets out of git with `${GITHUB_TOKEN}` style expansion.
- Tools from all configured servers are available at the same time.
- **Resources** expose catalogues (schemas, issue lists, doc trees) so Claude does not explore blindly. **Tools** perform actions.
- Use community servers for standard systems such as Jira. Build custom ones for team-specific workflows.
- If Claude prefers Grep over your better MCP tool, improve the MCP tool's description.

## 2.5 Built-in tools
| Need | Tool |
|---|---|
| Find text inside files | Grep |
| Find files by name or extension | Glob |
| Load a whole file | Read |
| Small change at unique text | Edit |
| Edit fails because text is not unique | Read, then Write |
| Run commands | Bash |

Explore step by step: Grep for entry points, Read to follow imports. To trace a function through wrappers, list all exported names first, then Grep each.

**Trap:** Reading every file up front.
