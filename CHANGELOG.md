# Changelog

All notable changes to `scrapier-amazon-bestsellers` are recorded here.
This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `amazon-bestsellers` endpoint.

### Added

- `AmazonBestsellers` and `AsyncAmazonBestsellers`, with identical surfaces.
- `bestsellers`, `iter_bestsellers` and `bestsellers_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- Accepted values exported as `LOCATION_VALUES`, so a caller can validate before spending a request.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-amazon-bestsellers` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `url` for the wire's `urls`.
- `location` for the wire's `location_name`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- The product name is ``name`` on these rows -- not ``title`` as on
``scrapier-amazon-product``, and not ``product_description`` as on
``scrapier-amazon-search``. Three endpoints, three spellings.

- ``position`` is the actual bestseller rank, so the order of the rows
is meaningful here in a way it is not on a search.

[0.1.0]: https://github.com/devscraper-007/scrapier-amazon-bestsellers/releases/tag/v0.1.0
