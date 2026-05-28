from typing import Any

import httpx
from django.conf import settings


class ExternalPriceServiceError(Exception):
    """Raised when the external price API cannot be reached or parsed."""


def fetch_external_prices() -> list[dict[str, Any]]:
    try:
        response = httpx.get(
            settings.EXTERNAL_PRICES_URL,
            timeout=settings.EXTERNAL_REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
        data = response.json()
        if not isinstance(data, list):
            raise ExternalPriceServiceError
        return data
    except (httpx.HTTPError, ValueError) as exc:
        raise ExternalPriceServiceError from exc
