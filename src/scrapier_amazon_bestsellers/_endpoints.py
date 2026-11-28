"""The one endpoint this package wraps: ``amazon-bestsellers``.

It is cursor paginated: the cursor locks the input and every filter in.

``ITEMS_KEY`` is the envelope key holding the rows, taken from a live
response rather than from a schema.
"""
from __future__ import annotations

from typing import NamedTuple, Tuple

__all__ = [
    "Endpoint",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "TERMINAL_JOB_STATUSES",
    "BULK_INPUT_KEY",
    "LOCATION_VALUES",
]


class Endpoint(NamedTuple):
    """Where to send, what to read back, and how long the server allows."""

    slug: str
    items_key: str
    timeout_sec: int
    paginated: bool


#: ``amazon-bestsellers`` - Amazon Bestsellers.
ENDPOINT = Endpoint(
    slug="amazon-bestsellers",
    items_key="products",
    timeout_sec=90,
    paginated=True,
)

#: Convenience aliases.
SLUG = ENDPOINT.slug
ITEMS_KEY = ENDPOINT.items_key

#: Statuses a v1 job never leaves.
TERMINAL_JOB_STATUSES = frozenset({"completed", "failed", "partial"})

#: What the array of inputs is called on the v1 job form.
BULK_INPUT_KEY = "urls"

# ── accepted values, so you can validate before spending a request ────

#: ``location`` - Which Amazon marketplace to read, by country name. Defaults to the United States.
LOCATION_VALUES: Tuple[str, ...] = (
    "United States", "Australia", "Belgium", "Brazil", "Canada", "France",
    "Germany", "India", "Italy", "Japan", "Mexico", "Netherlands",
    "Poland", "Saudi Arabia", "Singapore", "Spain", "Sweden",
    "United Arab Emirates", "Turkiye", "Egypt", "United Kingdom",
)
