# Lab 3: Structured extraction pipeline (3 hours)

Matches exercise 3 in the official guide. Needs `pip install pydantic`.

1. Complete the TODOs in `starter.py`.
2. Run `../../.venv/Scripts/python.exe check.py` until all nine checks pass.
3. Write three few-shot examples: a table invoice, an invoice in prose, and one with no tax ID.
4. Explain why the last check matters: 98 of 100 correct overall, yet receipts are right only a third of the time.

**Go live (optional):** pass the schema to Claude as a tool, with `tool_choice` forcing it. Make `tax_id` required, send an invoice without one, and compare with the nullable version. Then submit a small batch and match results by `custom_id`.

**Explain aloud:** Which errors does a strict schema remove, and which remain?
