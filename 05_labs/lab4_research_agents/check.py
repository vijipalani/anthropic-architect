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

import asyncio, time

def f(claim, value, source, date="2026"):
    return dict(claim=claim, value=value, source=source, date=date)

DATA = {"music": [f("AI use", "40%", "Survey A")], "film": [f("AI use", "55%", "Survey B")],
        "writing": [f("AI use", "20%", "Survey C", "2023")], "dance": []}
calls = {}

async def search(topic):
    calls[topic] = calls.get(topic, 0) + 1
    await asyncio.sleep(0.1)
    if topic == "games" or (topic == "music" and calls[topic] == 1):
        raise TimeoutError
    return DATA[topic]

def run(topics):
    calls.clear()
    return asyncio.run(m.coordinate(search, topics))

def parallel():
    t = time.perf_counter()
    run(["film", "writing", "dance"])
    return time.perf_counter() - t < 0.25

def structured_error():
    r = run(["games", "film"])
    return r[0]["status"] == "error" and r[0]["failure_type"] == "timeout" and r[0]["attempted"] and r[0]["alternatives"] and r[1]["status"] == "ok"

def report():
    return m.synthesise(run(["music", "film", "writing", "dance", "games"]))

def prompt_has_all():
    p = m.build_prompt("Summarise", DATA["music"])
    return all(x in p for x in ("Summarise", "AI use", "40%", "Survey A", "2026"))

check("1.3 prompt carries goal, claims, sources and dates", prompt_has_all)
check("1.3 subagents run in parallel", parallel)
check("5.3 transient timeout recovered locally", lambda: run(["music"])[0]["status"] == "ok" and calls["music"] == 2)
check("5.3 lasting failure returns structured context; others continue", structured_error)
check("5.3 empty result is still ok", lambda: run(["dance"])[0] == {"topic": "dance", "status": "ok", "findings": []})
check("5.6 conflicting values both kept with sources", lambda: {(v["value"], v["source"]) for v in report()["contested"][0]["values"]} == {("40%", "Survey A"), ("55%", "Survey B")})
check("5.6 a different year is not a conflict", lambda: [e["date"] for e in report()["established"]] == ["2023"])
check("5.3 gaps say why coverage is missing", lambda: {(g["topic"], g["reason"]) for g in report()["gaps"]} == {("games", "timeout"), ("dance", "no matches")})
sys.exit(bool(fails))
