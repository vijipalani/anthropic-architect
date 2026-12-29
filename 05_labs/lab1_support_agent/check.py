"""Run: ../../.venv/Scripts/python.exe check.py            (tests your starter.py)
       ../../.venv/Scripts/python.exe check.py --solution (tests solution.py)"""
import importlib, sys
m = importlib.import_module("solution" if "--solution" in sys.argv else "starter")
fails = 0

def check(name, fn):
    global fails
    try:
        ok, note = bool(fn()), ""
    except Exception as e:
        ok, note = False, f"  ({type(e).__name__}: {e})"
    fails += not ok
    print(("PASS  " if ok else "FAIL  ") + name + note)

def scripted(*replies):
    """Stand-in model: returns each scripted reply in turn."""
    it = iter(replies)
    return lambda messages: next(it)

def use(*calls, text=None):
    content = [{"type": "text", "text": text}] if text else []
    content += [{"type": "tool_use", "id": f"t{i}", "name": n, "input": a} for i, (n, a) in enumerate(calls)]
    return {"stop_reason": "tool_use", "content": content}

def end(text="All done"):
    return {"stop_reason": "end_turn", "content": [{"type": "text", "text": text}]}

ID = ("get_customer", {"email": "ana@example.com"})

def results(msgs):
    return [b["content"] for x in msgs if x["role"] == "user" and isinstance(x["content"], list) for b in x["content"]]

def loop_continues_past_text():
    s = {}
    text, _ = m.agent_loop(scripted(use(ID, text="I'm done checking, one moment"), end("Hello Ana")), "hi", s)
    return text == "Hello Ana" and s["verified_id"] == "C1"

def runs_all_tools_in_one_turn():
    _, msgs = m.agent_loop(scripted(use(ID), use(("lookup_order", {"order_id": "12345"}), ("lookup_order", {"order_id": "99999"})), end()), "x", {})
    last = msgs[-2]["content"]
    return [b["tool_use_id"] for b in last] == ["t0", "t1"]

def gate_blocks_unverified():
    s = {}
    _, msgs = m.agent_loop(scripted(use(("process_refund", {"amount": 50})), end()), "x", s)
    return "refunded" not in s and results(msgs)[0]["isError"]

def limit_blocks_large():
    s = {}
    _, msgs = m.agent_loop(scripted(use(ID), use(("process_refund", {"amount": 900})), use(("escalate_to_human", {"customer_id": "C1", "amount": 900})), end()), "x", s)
    r = results(msgs)[1]
    return "refunded" not in s and r["errorCategory"] == "business" and r["isRetryable"] is False and s["handoff"]["amount"] == 900

def limit_allows_exact():
    s = {}
    m.agent_loop(scripted(use(ID), use(("process_refund", {"amount": 500})), end()), "x", s)
    return s["refunded"] == 500

def dates_normalised():
    _, msgs = m.agent_loop(scripted(use(ID), use(("lookup_order", {"order_id": "12345"})), end()), "x", {})
    return results(msgs)[1]["ordered_at"] == "2026-01-01"

def transient_vs_empty():
    s = {"flaky": True}
    _, msgs = m.agent_loop(scripted(use(ID), use(("lookup_order", {"order_id": "0"})), use(("lookup_order", {"order_id": "0"})), end()), "x", s)
    r = results(msgs)
    return r[1]["isRetryable"] is True and r[2] == {"found": False}

check("1.1 loop follows stop_reason, not text", loop_continues_past_text)
check("1.1 every tool call in a turn gets a matching result", runs_all_tools_in_one_turn)
check("1.4 refund blocked before verification", gate_blocks_unverified)
check("1.5 refund over $500 blocked and escalated", limit_blocks_large)
check("1.5 refund of exactly $500 allowed", limit_allows_exact)
check("1.5 timestamps normalised after the call", dates_normalised)
check("2.2 timeout is retryable, no match is not an error", transient_vs_empty)
sys.exit(bool(fails))
