"""Lab 1: support agent. An offline stand-in plays the part of Claude."""
from datetime import datetime, timezone

REFUND_LIMIT = 500
CUSTOMERS = {"ana@example.com": {"customer_id": "C1", "name": "Ana"}}
ORDERS = {"12345": {"order_id": "12345", "customer_id": "C1", "total": 80, "ordered_at": 1767225600},
          "99999": {"order_id": "99999", "customer_id": "C1", "total": 900, "ordered_at": 1767225600}}


def error(category, message, retryable):
    """Structured tool error (task 2.2)."""
    return {"isError": True, "errorCategory": category,
            "isRetryable": retryable, "message": message}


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
    if name in ("lookup_order", "process_refund") and not state.get("verified_id"):
        return error("permission", "Verify the customer with get_customer first", False)
    if name == "process_refund" and args["amount"] > REFUND_LIMIT:
        return error("business", f"Refunds over ${REFUND_LIMIT} need a person. Use escalate_to_human", False)
    return None


def post_tool_hook(name, result, state):
    """Return the result Claude should see (tasks 1.5, 5.1).
    1. After a successful get_customer, store state["verified_id"].
    2. Convert a Unix "ordered_at" to an ISO date such as "2026-01-01"."""
    result = dict(result)
    if name == "get_customer" and result.get("found"):
        state["verified_id"] = result["customer_id"]
    if isinstance(result.get("ordered_at"), int):
        result["ordered_at"] = datetime.fromtimestamp(result["ordered_at"], timezone.utc).date().isoformat()
    return result


def agent_loop(model, user_message, state, safety_cap=20):
    """Drive the loop on stop_reason (task 1.1).
    model(messages) returns {"stop_reason": ..., "content": [blocks]}.
    Append the assistant content, run EVERY tool_use block through
    pre_tool_hook -> execute -> post_tool_hook, then append one user message of
    {"type": "tool_result", "tool_use_id": id, "content": result} blocks.
    Return (final_text, messages)."""
    messages = [{"role": "user", "content": user_message}]
    for _ in range(safety_cap):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            text = "".join(b["text"] for b in reply["content"] if b["type"] == "text")
            return text, messages
        results = []
        for block in reply["content"]:
            if block["type"] != "tool_use":
                continue
            name, args = block["name"], block["input"]
            result = pre_tool_hook(name, args, state)
            if result is None:
                result = post_tool_hook(name, execute(name, args, state), state)
            results.append({"type": "tool_result", "tool_use_id": block["id"], "content": result})
        messages.append({"role": "user", "content": results})
    raise RuntimeError("Safety cap reached; investigate rather than raising the cap")
