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

GOOD = dict(supplier="Acme", tax_id=None, category="software", category_detail=None, line_items=[10, 20], stated_total=30)

def rejects(**change):
    from pydantic import ValidationError
    try:
        m.Invoice(**{**GOOD, **change})
    except ValidationError:
        return True
    return False

def retry_has_feedback():
    seen = []
    def model(req):
        seen.append(req)
        return GOOD if "error" in req else {**GOOD, "stated_total": 99}
    r = m.extract(model, "DOC")
    return r["status"] == "ok" and r["attempts"] == 2 and seen[1]["document"] == "DOC" \
        and seen[1]["failed_extraction"]["stated_total"] == 99 and "30" in seen[1]["error"]

def stops_when_stuck():
    calls = []
    r = m.extract(lambda q: calls.append(1) or {**GOOD, "stated_total": 99}, "DOC", max_attempts=5)
    return r["status"] == "human_review" and len(calls) == 2

def segments():
    rows = [dict(doc_type="invoice", field="total", correct=True)] * 97 + [dict(doc_type="receipt", field="total", correct=c) for c in (True, False, False)]
    a = m.accuracy_by_segment(rows)
    return a[("invoice", "total")] == 1 and abs(a[("receipt", "total")] - 1 / 3) < 1e-9

check("4.3 missing tax ID accepted as null", lambda: m.Invoice(**GOOD).tax_id is None)
check("4.3 unknown category rejected", lambda: rejects(category="banana"))
check("4.3 'other' needs a detail", lambda: rejects(category="other"))
check("4.4 totals that do not add up rejected", lambda: rejects(stated_total=31))
check("4.4 retry sends document, failed output and error", retry_has_feedback)
check("4.4 stops when retrying cannot help", stops_when_stuck)
check("4.5 only failed batch items resubmitted", lambda: m.batch_retry_ids([dict(custom_id="a", type="succeeded"), dict(custom_id="b", type="errored"), dict(custom_id="c", type="expired")]) == ["b", "c"])
check("4.5 30-hour SLA allows a 6-hour interval", lambda: m.max_submit_interval(30) == 6)
check("5.5 overall 98% hides a 33% segment", segments)
sys.exit(bool(fails))
