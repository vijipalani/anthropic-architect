"""Lab 4: coordinator, parallel subagents, error propagation, provenance."""
import asyncio


def build_prompt(goal, findings):
    """Subagent prompt (task 1.3). Subagents inherit nothing, so include the goal and,
    for every finding, its claim, value, source and date."""
    lines = [f"Goal: {goal}", "Findings:"]
    lines += [f"- {f['claim']}: {f['value']} [source: {f['source']}, date: {f['date']}]" for f in findings]
    return "\n".join(lines)


async def run_subagent(search, topic, retries=1):
    """Await search(topic), which returns a list of findings or raises TimeoutError (task 5.3).
    Retry a timeout `retries` times. Return
    {"topic", "status": "ok", "findings"} (an empty list is still ok), or
    {"topic", "status": "error", "failure_type": "timeout", "attempted", "partial_results", "alternatives"}."""
    for _ in range(retries + 1):
        try:
            return {"topic": topic, "status": "ok", "findings": await search(topic)}
        except TimeoutError:
            pass
    return {"topic": topic, "status": "error", "failure_type": "timeout",
            "attempted": f"search({topic!r}) x{retries + 1}", "partial_results": [],
            "alternatives": ["narrow the query", "use document analysis instead"]}


async def coordinate(search, topics):
    """Run all subagents in parallel and return their results in order (tasks 1.2, 1.3)."""
    return list(await asyncio.gather(*(run_subagent(search, t) for t in topics)))


def synthesise(results):
    """Return {"established", "contested", "gaps"} (task 5.6).
    Group findings by (claim, date). One distinct value: established. Several: contested.
    Each entry: {"claim", "date", "values": [{"value", "source"}, ...]}.
    gaps: list of {"topic", "reason"}: "timeout" for errors, "no matches" for empty results."""
    groups, gaps = {}, []
    for r in results:
        if r["status"] == "error":
            gaps.append({"topic": r["topic"], "reason": r["failure_type"]})
        elif not r["findings"]:
            gaps.append({"topic": r["topic"], "reason": "no matches"})
        for f in r.get("findings", []):
            groups.setdefault((f["claim"], f["date"]), []).append({"value": f["value"], "source": f["source"]})
    report = {"established": [], "contested": [], "gaps": gaps}
    for (claim, date), values in groups.items():
        kind = "contested" if len({v["value"] for v in values}) > 1 else "established"
        report[kind].append({"claim": claim, "date": date, "values": values})
    return report
