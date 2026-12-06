# this file is @generated
"""Webhooks events API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    EventType,
    WebhookEvent,
    WebhookEventList,
)
from ..serialization import UNSET, Unset
from ._pages import (
    AsyncWebhooksEventsListPage,
    WebhooksEventsListPage,
)
from ._pagination import (
    AsyncPaginator,
    CursorPaging,
)
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    serialize_query_params,
)


class AsyncWebhooksEvents(ApiBaseAsync):
    """Webhooks events API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncWebhooksEventsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncWebhooksEventsWithRawResponse(self)

    def list(
        self,
        *,
        limit: int | None = None,
        after: str | None = None,
        type: builtins.list[EventType] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[WebhookEvent, AsyncWebhooksEventsListPage]:
        """List events

        Every payload sent to your v2 endpoints in the last 30 days (`WEBHOOK_RETENTION_DAYS` when
        self-hosted), newest first, exactly as sent: to catch up after an outage. Events no endpoint
        subscribed to, v1-only events and test events are not kept. Needs an unrestricted key.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`). Here a cursor expires with its event, after 30 days by default.
        :param type: Only the events of these types: repeat the parameter for several (`?type=invoice.paid&type=invoice.voided`)."""

        async def fetch(page_param: str | None) -> WebhookEventList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/webhooks/events",
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
                            "type": type,
                        },
                    ),
                    error_types={
                        "default": _models.Problem,
                    },
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                )
            )
            return decode_response(response, WebhookEventList)

        paging = CursorPaging[WebhookEventList, WebhookEvent](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncWebhooksEventsListPage._first(fetch, after, paging)
        )

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookEvent:
        """Get an event

        Its payload exactly as its endpoints at a v2 version received it, while it is kept. Needs an
        unrestricted key."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/webhooks/events/{id}",
                path_params={
                    "id": id,
                },
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        decoded: WebhookEvent = decode_response(response, WebhookEvent)
        return decoded


class AsyncWebhooksEventsWithRawResponse:
    """The methods of :class:`AsyncWebhooksEvents`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncWebhooksEvents) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)


class WebhooksEvents(ApiBaseSync):
    """Webhooks events API."""

    @property
    def with_raw_response(self) -> WebhooksEventsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return WebhooksEventsWithRawResponse(self)

    def list(
        self,
        *,
        limit: int | None = None,
        after: str | None = None,
        type: builtins.list[EventType] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhooksEventsListPage:
        """List events

        Every payload sent to your v2 endpoints in the last 30 days (`WEBHOOK_RETENTION_DAYS` when
        self-hosted), newest first, exactly as sent: to catch up after an outage. Events no endpoint
        subscribed to, v1-only events and test events are not kept. Needs an unrestricted key.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`). Here a cursor expires with its event, after 30 days by default.
        :param type: Only the events of these types: repeat the parameter for several (`?type=invoice.paid&type=invoice.voided`)."""

        def fetch(page_param: str | None) -> WebhookEventList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/webhooks/events",
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
                            "type": type,
                        },
                    ),
                    error_types={
                        "default": _models.Problem,
                    },
                    extra_headers=extra_headers,
                    extra_query=extra_query,
                    extra_body=extra_body,
                    timeout=timeout,
                    max_retries=max_retries,
                )
            )
            return decode_response(response, WebhookEventList)

        paging = CursorPaging[WebhookEventList, WebhookEvent](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return WebhooksEventsListPage._first(fetch, after, paging)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookEvent:
        """Get an event

        Its payload exactly as its endpoints at a v2 version received it, while it is kept. Needs an
        unrestricted key."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/webhooks/events/{id}",
                path_params={
                    "id": id,
                },
                error_types={
                    "default": _models.Problem,
                },
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=max_retries,
            )
        )
        decoded: WebhookEvent = decode_response(response, WebhookEvent)
        return decoded


class WebhooksEventsWithRawResponse:
    """The methods of :class:`WebhooksEvents`, returning an :class:`APIResponse`."""

    def __init__(self, resource: WebhooksEvents) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
