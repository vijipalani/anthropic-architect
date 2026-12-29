# Lab 1: Support agent with escalation (3 hours)

Matches exercise 1 in the official guide.

1. Complete the four TODOs in `starter.py`: `error`, `pre_tool_hook`, `post_tool_hook`, `agent_loop`.
2. Run `../../.venv/Scripts/python.exe check.py` until all seven checks pass.
3. Write tool descriptions for `get_customer` and `lookup_order` that Claude could not confuse. Compare with the example in `03_topics/domain2_tools_and_mcp.md`.
4. Write down what belongs in the `escalate_to_human` handoff.

**Go live (optional):** replace the scripted model with real Claude API calls and your tool descriptions. Shorten both descriptions to three words and watch what happens to tool selection.

**Explain aloud:** Why is the refund limit in a hook and not the system prompt? Why is `safety_cap` not the stopping rule?
