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
    # TODO: add the fields and a validator
    pass


def extract(model, document, max_attempts=3):
    """Validation-retry loop (task 4.4).
    model(request) returns a dict. The first request is {"document": document}.
    A retry adds "failed_extraction" and "error" (the specific validation text).
    Return {"status": "ok", "data": Invoice, "attempts": n} or
    {"status": "human_review", "error": text, "attempts": n}.
    Stop early if the model repeats the same output: another retry will not help."""
    # TODO: write this
    raise NotImplementedError


def batch_retry_ids(results):
    """Return the custom_id of each batch result whose type is not "succeeded" (task 4.5)."""
    # TODO: write this
    raise NotImplementedError


def max_submit_interval(sla_hours, processing_hours=24):
    """Longest gap between batch submissions that still meets the SLA (task 4.5)."""
    # TODO: write this
    raise NotImplementedError


def accuracy_by_segment(rows):
    """rows: {"doc_type", "field", "correct"}. Return {(doc_type, field): accuracy} (task 5.5)."""
    # TODO: write this
    raise NotImplementedError
