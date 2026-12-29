"""Lab 4: coordinator, parallel subagents, error propagation, provenance."""
import asyncio


def build_prompt(goal, findings):
    """Subagent prompt (task 1.3). Subagents inherit nothing, so include the goal and,
    for every finding, its claim, value, source and date."""
    # TODO: write this
    raise NotImplementedError


async def run_subagent(search, topic, retries=1):
    """Await search(topic), which returns a list of findings or raises TimeoutError (task 5.3).
    Retry a timeout `retries` times. Return
    {"topic", "status": "ok", "findings"} (an empty list is still ok), or
    {"topic", "status": "error", "failure_type": "timeout", "attempted", "partial_results", "alternatives"}."""
    # TODO: write this
    raise NotImplementedError


async def coordinate(search, topics):
    """Run all subagents in parallel and return their results in order (tasks 1.2, 1.3)."""
    # TODO: write this
    raise NotImplementedError


def synthesise(results):
    """Return {"established", "contested", "gaps"} (task 5.6).
    Group findings by (claim, date). One distinct value: established. Several: contested.
    Each entry: {"claim", "date", "values": [{"value", "source"}, ...]}.
    gaps: list of {"topic", "reason"}: "timeout" for errors, "no matches" for empty results."""
    # TODO: write this
    raise NotImplementedError
