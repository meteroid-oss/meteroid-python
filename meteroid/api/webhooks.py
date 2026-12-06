# this file is @generated
"""Webhooks API."""

from __future__ import annotations

import functools

from .common import (
    ApiBaseAsync,
    ApiBaseSync,
)
from .webhooks_deliveries import (
    AsyncWebhooksDeliveries,
    AsyncWebhooksDeliveriesWithRawResponse,
    WebhooksDeliveries,
    WebhooksDeliveriesWithRawResponse,
)
from .webhooks_endpoints import (
    AsyncWebhooksEndpoints,
    AsyncWebhooksEndpointsWithRawResponse,
    WebhooksEndpoints,
    WebhooksEndpointsWithRawResponse,
)
from .webhooks_events import (
    AsyncWebhooksEvents,
    AsyncWebhooksEventsWithRawResponse,
    WebhooksEvents,
    WebhooksEventsWithRawResponse,
)


class AsyncWebhooks(ApiBaseAsync):
    """Webhooks API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncWebhooksWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncWebhooksWithRawResponse(self)

    @functools.cached_property
    def deliveries(self) -> AsyncWebhooksDeliveries:
        """The deliveries API."""
        return AsyncWebhooksDeliveries(self._cfg, self._httpx_client)

    @functools.cached_property
    def endpoints(self) -> AsyncWebhooksEndpoints:
        """The endpoints API."""
        return AsyncWebhooksEndpoints(self._cfg, self._httpx_client)

    @functools.cached_property
    def events(self) -> AsyncWebhooksEvents:
        """The events API."""
        return AsyncWebhooksEvents(self._cfg, self._httpx_client)


class AsyncWebhooksWithRawResponse:
    """The methods of :class:`AsyncWebhooks`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncWebhooks) -> None:
        self._resource = resource

    @property
    def deliveries(self) -> AsyncWebhooksDeliveriesWithRawResponse:
        """The deliveries API."""
        return AsyncWebhooksDeliveriesWithRawResponse(self._resource.deliveries)

    @property
    def endpoints(self) -> AsyncWebhooksEndpointsWithRawResponse:
        """The endpoints API."""
        return AsyncWebhooksEndpointsWithRawResponse(self._resource.endpoints)

    @property
    def events(self) -> AsyncWebhooksEventsWithRawResponse:
        """The events API."""
        return AsyncWebhooksEventsWithRawResponse(self._resource.events)


class Webhooks(ApiBaseSync):
    """Webhooks API."""

    @property
    def with_raw_response(self) -> WebhooksWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return WebhooksWithRawResponse(self)

    @functools.cached_property
    def deliveries(self) -> WebhooksDeliveries:
        """The deliveries API."""
        return WebhooksDeliveries(self._cfg, self._httpx_client)

    @functools.cached_property
    def endpoints(self) -> WebhooksEndpoints:
        """The endpoints API."""
        return WebhooksEndpoints(self._cfg, self._httpx_client)

    @functools.cached_property
    def events(self) -> WebhooksEvents:
        """The events API."""
        return WebhooksEvents(self._cfg, self._httpx_client)


class WebhooksWithRawResponse:
    """The methods of :class:`Webhooks`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Webhooks) -> None:
        self._resource = resource

    @property
    def deliveries(self) -> WebhooksDeliveriesWithRawResponse:
        """The deliveries API."""
        return WebhooksDeliveriesWithRawResponse(self._resource.deliveries)

    @property
    def endpoints(self) -> WebhooksEndpointsWithRawResponse:
        """The endpoints API."""
        return WebhooksEndpointsWithRawResponse(self._resource.endpoints)

    @property
    def events(self) -> WebhooksEventsWithRawResponse:
        """The events API."""
        return WebhooksEventsWithRawResponse(self._resource.events)
