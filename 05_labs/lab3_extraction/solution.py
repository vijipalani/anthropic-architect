"""Lab 3: structured extraction with validation, retry and review routing."""
from typing import Literal, Optional
from pydantic import BaseModel, ValidationError, model_validator


class Invoice(BaseModel):
    """Extraction schema (tasks 4.3, 4.4).
    - supplier: required text
    - tax_id: text or None, because some invoices have none
    - category: "software", "travel" or "other"
    - category_detail: text or None; required when category is "other"
    - line_items: list of numbers
    - stated_total: number
    Reject totals that differ from the sum of line items by more than 0.01."""
    supplier: str
    tax_id: Optional[str] = None
    category: Literal["software", "travel", "other"]
    category_detail: Optional[str] = None
    line_items: list[float]
    stated_total: float

    @model_validator(mode="after")
    def semantic_checks(self):
        if self.category == "other" and not self.category_detail:
            raise ValueError("category_detail is required when category is other")
        if abs(sum(self.line_items) - self.stated_total) > 0.01:
            raise ValueError(f"line items sum to {sum(self.line_items)}, stated_total is {self.stated_total}")
        return self


def extract(model, document, max_attempts=3):
    """Validation-retry loop (task 4.4).
    model(request) returns a dict. The first request is {"document": document}.
    A retry adds "failed_extraction" and "error" (the specific validation text).
    Return {"status": "ok", "data": Invoice, "attempts": n} or
    {"status": "human_review", "error": text, "attempts": n}.
    Stop early if the model repeats the same output: another retry will not help."""
    request, previous = {"document": document}, None
    for attempt in range(1, max_attempts + 1):
        raw = model(request)
        try:
            return {"status": "ok", "data": Invoice(**raw), "attempts": attempt}
        except ValidationError as e:
            message = str(e)
        if raw == previous:
            break
        previous = raw
        request = {"document": document, "failed_extraction": raw, "error": message}
    return {"status": "human_review", "error": message, "attempts": attempt}


def batch_retry_ids(results):
    """Return the custom_id of each batch result whose type is not "succeeded" (task 4.5)."""
    return [r["custom_id"] for r in results if r["type"] != "succeeded"]


def max_submit_interval(sla_hours, processing_hours=24):
    """Longest gap between batch submissions that still meets the SLA (task 4.5)."""
    return sla_hours - processing_hours


def accuracy_by_segment(rows):
    """rows: {"doc_type", "field", "correct"}. Return {(doc_type, field): accuracy} (task 5.5)."""
    groups = {}
    for r in rows:
        groups.setdefault((r["doc_type"], r["field"]), []).append(r["correct"])
    return {k: sum(v) / len(v) for k, v in groups.items()}
