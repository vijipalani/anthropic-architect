"""Lab 1: support agent. An offline stand-in plays the part of Claude."""
from datetime import datetime, timezone

REFUND_LIMIT = 500
CUSTOMERS = {"ana@example.com": {"customer_id": "C1", "name": "Ana"}}
ORDERS = {"12345": {"order_id": "12345", "customer_id": "C1", "total": 80, "ordered_at": 1767225600},
          "99999": {"order_id": "99999", "customer_id": "C1", "total": 900, "ordered_at": 1767225600}}


def error(category, message, retryable):
    """Structured tool error (task 2.2)."""
    # TODO: write this
    raise NotImplementedError


def execute(name, args, state):
    """Backend tools. Provided for you."""
    if name == "get_customer":
        c = CUSTOMERS.get(args["email"])
        return {"found": bool(c), **(c or {})}
    if name == "lookup_order":
        state["lookups"] = state.get("lookups", 0) + 1
        if state.get("flaky") and state["lookups"] == 1:
            return error("transient", "Order service timed out", True)
        o = ORDERS.get(args["order_id"])
        return {"found": bool(o), **(o or {})}
    if name == "process_refund":
        state["refunded"] = args["amount"]
        return {"refunded": args["amount"]}
    if name == "escalate_to_human":
        state["handoff"] = args
        return {"escalated": True}
    return error("validation", f"Unknown tool {name}", False)


def pre_tool_hook(name, args, state):
    """Return None to allow the call, or a structured error to block it (tasks 1.4, 1.5).
    1. Block lookup_order and process_refund until state["verified_id"] is set.
    2. Block refunds above REFUND_LIMIT with category "business"."""
    # TODO: write this
    raise NotImplementedError


def post_tool_hook(name, result, state):
    """Return the result Claude should see (tasks 1.5, 5.1).
    1. After a successful get_customer, store state["verified_id"].
    2. Convert a Unix "ordered_at" to an ISO date such as "2026-01-01"."""
    # TODO: write this
    raise NotImplementedError


def agent_loop(model, user_message, state, safety_cap=20):
    """Drive the loop on stop_reason (task 1.1).
    model(messages) returns {"stop_reason": ..., "content": [blocks]}.
    Append the assistant content, run EVERY tool_use block through
    pre_tool_hook -> execute -> post_tool_hook, then append one user message of
    {"type": "tool_result", "tool_use_id": id, "content": result} blocks.
    Return (final_text, messages)."""
    messages = [{"role": "user", "content": user_message}]
    # TODO: write this
    raise NotImplementedError
