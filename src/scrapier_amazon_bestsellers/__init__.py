"""Official Python client for the Scrapier ``amazon-bestsellers`` endpoint.

Scrape any Amazon Best Sellers category, in rank order.

Walks an Amazon Best Sellers list in rank order, with the category path
and the subcategories on each row.

::

    from scrapier_amazon_bestsellers import AmazonBestsellers

    client = AmazonBestsellers(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    top = client.bestsellers(category_url, max_items=100)
    for item in top:
        print(item["position"], item["name"], item["price"])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncAmazonBestsellers` is the same surface, awaited.

One package per endpoint: this one wraps ``amazon-bestsellers`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY, LOCATION_VALUES
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncAmazonBestsellers
from .client import AmazonBestsellers
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "AmazonBestsellers",
    "AsyncAmazonBestsellers",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
    "LOCATION_VALUES",
]
