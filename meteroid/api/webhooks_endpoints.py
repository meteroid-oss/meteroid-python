# this file is @generated
"""Webhooks endpoints API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    CreatedWebhookEndpoint,
    CreateWebhookEndpoint,
    DeliveryStatus,
    EventType,
    Order,
    OrderLiteral,
    UpdateWebhookEndpoint,
    WebhookDelivery,
    WebhookDeliveryList,
    WebhookEndpoint,
    WebhookEndpointList,
    WebhookHeaderInput,
    WebhookSecret,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncWebhooksEndpointsListDeliveriesPage,
    AsyncWebhooksEndpointsListPage,
    WebhooksEndpointsListDeliveriesPage,
    WebhooksEndpointsListPage,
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
    header_value,
    serialize_query_params,
)

if t.TYPE_CHECKING:
    from ..models import (
        WebhookHeaderInputParam,
    )


class AsyncWebhooksEndpoints(ApiBaseAsync):
    """Webhooks endpoints API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncWebhooksEndpointsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncWebhooksEndpointsWithRawResponse(self)

    def list(
        self,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[WebhookEndpoint, AsyncWebhooksEndpointsListPage]:
        """List webhook endpoints

        The tenant's endpoints, newest first unless `order=asc`, paged by cursor (a tenant has 50 at
        most).

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        async def fetch(page_param: str | None) -> WebhookEndpointList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/webhooks/endpoints",
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
                            "order": order,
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
            return decode_response(response, WebhookEndpointList)

        paging = CursorPaging[WebhookEndpointList, WebhookEndpoint](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncWebhooksEndpointsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        url: str,
        description: str | None | Unset = UNSET,
        event_types: builtins.list[EventType] | None = None,
        headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam] | None = None,
        rate_limit_per_sec: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreatedWebhookEndpoint:
        """Create a webhook endpoint

        Answers the endpoint with its signing secret. A retry under the same `Idempotency-Key` does
        not create another, and answers `409 idempotency_response_not_kept` naming it, never the
        secret again: read it with `GET …/secret`. Its
        `api_version` is the request's `Meteroid-Version`, or the latest version when the request
        sends none: its payloads keep that shape until it is changed.

        :param description: What the endpoint is for; blank reads as none.
        :param event_types: As a payload's `type` names them; every event type of its `api_version` but the beta ones when empty.
        :param headers: Headers to send with every delivery.
        :param rate_limit_per_sec: Deliveries started per second, at most: 1 to 1000; none by default.
        :param url: HTTPS; private and loopback addresses are refused unless the instance allows them.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/endpoints",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateWebhookEndpoint(
                        description=description,
                        event_types=event_types,
                        headers=headers,
                        rate_limit_per_sec=rate_limit_per_sec,
                        url=url,
                    ),
                    CreateWebhookEndpoint,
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
        return decode_response(response, CreatedWebhookEndpoint)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookEndpoint:
        """Get a webhook endpoint

        An archived endpoint is not found. Its signing secret is read with `GET …/secret`."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/webhooks/endpoints/{id}",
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
        return decode_response(response, WebhookEndpoint)

    async def update(
        self,
        id: str,
        *,
        api_version: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        disabled: bool | None | Unset = UNSET,
        event_types: builtins.list[EventType] | None | Unset = UNSET,
        headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam]
        | None
        | Unset = UNSET,
        rate_limit_per_sec: int | None | Unset = UNSET,
        url: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookEndpoint:
        """Update a webhook endpoint

        A JSON merge patch. Enabling an endpoint again (`disabled: false`) resets its failure count;
        one whose sensitive header has no value cannot be enabled. `api_version` pins its payloads to
        another published version: the events after the patch are rendered at it, those already
        queued keep the shape they were rendered in.

        :param api_version: Pins its payloads to a published version (`2026-12-04`), from its next event on; it cannot be removed.
        :param description: `null` clears it.
        :param disabled: `true` disables it (`disabled_reason: manual`); `false` enables it again and resets its failure count.
        :param event_types: Replaces the list; empty receives every event type of its `api_version` but the beta ones (API v1's event types with no `api_version`).
        :param headers: Replaces the list; a sensitive header sent without a value keeps the one it has.
        :param rate_limit_per_sec: 1 to 1000; `null` removes the limit.
        :param url: Another HTTPS URL, checked as on create."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/webhooks/endpoints/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateWebhookEndpoint(
                        api_version=api_version,
                        description=description,
                        disabled=disabled,
                        event_types=event_types,
                        headers=headers,
                        rate_limit_per_sec=rate_limit_per_sec,
                        url=url,
                    ),
                    UpdateWebhookEndpoint,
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
        return decode_response(response, WebhookEndpoint)

    async def archive(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookEndpoint:
        """Archive a webhook endpoint

        It receives nothing from then on: its pending deliveries are cancelled, and it is no longer
        read, listed or counted against the tenant's 50. Answers the endpoint archived; archiving is
        final.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/endpoints/{id}/archive",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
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
        return decode_response(response, WebhookEndpoint)

    def list_deliveries(
        self,
        id: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        status: builtins.list[DeliveryStatus] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[WebhookDelivery, AsyncWebhooksEndpointsListDeliveriesPage]:
        """List a webhook endpoint's deliveries

        Newest first, paged by cursor; narrowed to some `status`es.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`). Here a cursor expires with its delivery, purged after 30 days by default (`WEBHOOK_RETENTION_DAYS` when self-hosted, 2 at least).
        :param status: Only the deliveries in one of these states: repeat the parameter for several (`?status=pending&status=failed`)."""

        async def fetch(page_param: str | None) -> WebhookDeliveryList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/webhooks/endpoints/{id}/deliveries",
                    path_params={
                        "id": id,
                    },
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
                            "status": status,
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
            return decode_response(response, WebhookDeliveryList)

        paging = CursorPaging[WebhookDeliveryList, WebhookDelivery](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncWebhooksEndpointsListDeliveriesPage._first(
                fetch, after, paging
            )
        )

    async def rotate_secret(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookSecret:
        """Rotate a webhook endpoint's signing secret

        The secret it replaces signs beside the new one for 24 hours, as does every secret rotated
        out within those 24 hours, so a consumer rolls over without dropping events however often it
        rotates (10 such secrets at most: past that, rotate again once the oldest expires). A retry
        under the same `Idempotency-Key` rotates once and does not answer the secret again: read it
        with `GET …/secret`.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/endpoints/{id}/rotate-secret",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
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
        return decode_response(response, WebhookSecret)

    async def retrieve_secret(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookSecret:
        """Get a webhook endpoint's signing secret

        The current secret, the one a delivery's first signature is made with. A secret rotated out
        within the last 24 hours still signs beside it but is not read back."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/webhooks/endpoints/{id}/secret",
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
        return decode_response(response, WebhookSecret)

    async def test(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookDelivery:
        """Send a test event

        Queues one `webhook.test` event for the endpoint at once, signed as every delivery is: in
        v2's envelope `{id, type, created_at, api_version, data: {endpoint}}` for an endpoint at a v2
        version, in v1's payload for one created through v1. Its delivery is `manual`, read and
        resent as any other; it is never listed among the events. Refused while the endpoint is
        disabled.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/endpoints/{id}/test",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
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
        return decode_response(response, WebhookDelivery)


class AsyncWebhooksEndpointsWithRawResponse:
    """The methods of :class:`AsyncWebhooksEndpoints`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncWebhooksEndpoints) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.list_deliveries = async_to_raw_response_wrapper(resource.list_deliveries)
        self.rotate_secret = async_to_raw_response_wrapper(resource.rotate_secret)
        self.retrieve_secret = async_to_raw_response_wrapper(resource.retrieve_secret)
        self.test = async_to_raw_response_wrapper(resource.test)


class WebhooksEndpoints(ApiBaseSync):
    """Webhooks endpoints API."""

    @property
    def with_raw_response(self) -> WebhooksEndpointsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return WebhooksEndpointsWithRawResponse(self)

    def list(
        self,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhooksEndpointsListPage:
        """List webhook endpoints

        The tenant's endpoints, newest first unless `order=asc`, paged by cursor (a tenant has 50 at
        most).

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first. Send the same one with each page's cursor."""

        def fetch(page_param: str | None) -> WebhookEndpointList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/webhooks/endpoints",
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
                            "order": order,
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
            return decode_response(response, WebhookEndpointList)

        paging = CursorPaging[WebhookEndpointList, WebhookEndpoint](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return WebhooksEndpointsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        url: str,
        description: str | None | Unset = UNSET,
        event_types: builtins.list[EventType] | None = None,
        headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam] | None = None,
        rate_limit_per_sec: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CreatedWebhookEndpoint:
        """Create a webhook endpoint

        Answers the endpoint with its signing secret. A retry under the same `Idempotency-Key` does
        not create another, and answers `409 idempotency_response_not_kept` naming it, never the
        secret again: read it with `GET …/secret`. Its
        `api_version` is the request's `Meteroid-Version`, or the latest version when the request
        sends none: its payloads keep that shape until it is changed.

        :param description: What the endpoint is for; blank reads as none.
        :param event_types: As a payload's `type` names them; every event type of its `api_version` but the beta ones when empty.
        :param headers: Headers to send with every delivery.
        :param rate_limit_per_sec: Deliveries started per second, at most: 1 to 1000; none by default.
        :param url: HTTPS; private and loopback addresses are refused unless the instance allows them.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/endpoints",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateWebhookEndpoint(
                        description=description,
                        event_types=event_types,
                        headers=headers,
                        rate_limit_per_sec=rate_limit_per_sec,
                        url=url,
                    ),
                    CreateWebhookEndpoint,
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
        return decode_response(response, CreatedWebhookEndpoint)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookEndpoint:
        """Get a webhook endpoint

        An archived endpoint is not found. Its signing secret is read with `GET …/secret`."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/webhooks/endpoints/{id}",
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
        return decode_response(response, WebhookEndpoint)

    def update(
        self,
        id: str,
        *,
        api_version: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        disabled: bool | None | Unset = UNSET,
        event_types: builtins.list[EventType] | None | Unset = UNSET,
        headers: t.Sequence[WebhookHeaderInput | WebhookHeaderInputParam]
        | None
        | Unset = UNSET,
        rate_limit_per_sec: int | None | Unset = UNSET,
        url: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookEndpoint:
        """Update a webhook endpoint

        A JSON merge patch. Enabling an endpoint again (`disabled: false`) resets its failure count;
        one whose sensitive header has no value cannot be enabled. `api_version` pins its payloads to
        another published version: the events after the patch are rendered at it, those already
        queued keep the shape they were rendered in.

        :param api_version: Pins its payloads to a published version (`2026-12-04`), from its next event on; it cannot be removed.
        :param description: `null` clears it.
        :param disabled: `true` disables it (`disabled_reason: manual`); `false` enables it again and resets its failure count.
        :param event_types: Replaces the list; empty receives every event type of its `api_version` but the beta ones (API v1's event types with no `api_version`).
        :param headers: Replaces the list; a sensitive header sent without a value keeps the one it has.
        :param rate_limit_per_sec: 1 to 1000; `null` removes the limit.
        :param url: Another HTTPS URL, checked as on create."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/webhooks/endpoints/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateWebhookEndpoint(
                        api_version=api_version,
                        description=description,
                        disabled=disabled,
                        event_types=event_types,
                        headers=headers,
                        rate_limit_per_sec=rate_limit_per_sec,
                        url=url,
                    ),
                    UpdateWebhookEndpoint,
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
        return decode_response(response, WebhookEndpoint)

    def archive(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookEndpoint:
        """Archive a webhook endpoint

        It receives nothing from then on: its pending deliveries are cancelled, and it is no longer
        read, listed or counted against the tenant's 50. Answers the endpoint archived; archiving is
        final.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/endpoints/{id}/archive",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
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
        return decode_response(response, WebhookEndpoint)

    def list_deliveries(
        self,
        id: str,
        *,
        limit: int | None = None,
        after: str | None = None,
        status: builtins.list[DeliveryStatus] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhooksEndpointsListDeliveriesPage:
        """List a webhook endpoint's deliveries

        Newest first, paged by cursor; narrowed to some `status`es.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`). Here a cursor expires with its delivery, purged after 30 days by default (`WEBHOOK_RETENTION_DAYS` when self-hosted, 2 at least).
        :param status: Only the deliveries in one of these states: repeat the parameter for several (`?status=pending&status=failed`)."""

        def fetch(page_param: str | None) -> WebhookDeliveryList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/webhooks/endpoints/{id}/deliveries",
                    path_params={
                        "id": id,
                    },
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
                            "status": status,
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
            return decode_response(response, WebhookDeliveryList)

        paging = CursorPaging[WebhookDeliveryList, WebhookDelivery](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return WebhooksEndpointsListDeliveriesPage._first(fetch, after, paging)

    def rotate_secret(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookSecret:
        """Rotate a webhook endpoint's signing secret

        The secret it replaces signs beside the new one for 24 hours, as does every secret rotated
        out within those 24 hours, so a consumer rolls over without dropping events however often it
        rotates (10 such secrets at most: past that, rotate again once the oldest expires). A retry
        under the same `Idempotency-Key` rotates once and does not answer the secret again: read it
        with `GET …/secret`.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/endpoints/{id}/rotate-secret",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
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
        return decode_response(response, WebhookSecret)

    def retrieve_secret(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookSecret:
        """Get a webhook endpoint's signing secret

        The current secret, the one a delivery's first signature is made with. A secret rotated out
        within the last 24 hours still signs beside it but is not read back."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/webhooks/endpoints/{id}/secret",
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
        return decode_response(response, WebhookSecret)

    def test(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookDelivery:
        """Send a test event

        Queues one `webhook.test` event for the endpoint at once, signed as every delivery is: in
        v2's envelope `{id, type, created_at, api_version, data: {endpoint}}` for an endpoint at a v2
        version, in v1's payload for one created through v1. Its delivery is `manual`, read and
        resent as any other; it is never listed among the events. Refused while the endpoint is
        disabled.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/endpoints/{id}/test",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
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
        return decode_response(response, WebhookDelivery)


class WebhooksEndpointsWithRawResponse:
    """The methods of :class:`WebhooksEndpoints`, returning an :class:`APIResponse`."""

    def __init__(self, resource: WebhooksEndpoints) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.list_deliveries = to_raw_response_wrapper(resource.list_deliveries)
        self.rotate_secret = to_raw_response_wrapper(resource.rotate_secret)
        self.retrieve_secret = to_raw_response_wrapper(resource.retrieve_secret)
        self.test = to_raw_response_wrapper(resource.test)
