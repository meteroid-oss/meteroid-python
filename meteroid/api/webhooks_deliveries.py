# this file is @generated
"""Webhooks deliveries API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    WebhookDelivery,
)
from ..serialization import UNSET, Unset
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    header_value,
)


class AsyncWebhooksDeliveries(ApiBaseAsync):
    """Webhooks deliveries API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncWebhooksDeliveriesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncWebhooksDeliveriesWithRawResponse(self)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookDelivery:
        """Get a webhook delivery

        One event queued for one endpoint, as its endpoint's deliveries list it: where it is in its
        retry cycle and the last answer."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/webhooks/deliveries/{id}",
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
        return decode_response(response, WebhookDelivery)

    async def resend(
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
        """Resend a webhook delivery

        Sends the event to the same endpoint again, now, as the same delivery (then `manual`).
        Attempt numbers continue from the last; an ended delivery gets a fresh retry budget. Refused
        while the endpoint is disabled or the delivery is being sent.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/deliveries/{id}/resend",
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


class AsyncWebhooksDeliveriesWithRawResponse:
    """The methods of :class:`AsyncWebhooksDeliveries`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncWebhooksDeliveries) -> None:
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.resend = async_to_raw_response_wrapper(resource.resend)


class WebhooksDeliveries(ApiBaseSync):
    """Webhooks deliveries API."""

    @property
    def with_raw_response(self) -> WebhooksDeliveriesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return WebhooksDeliveriesWithRawResponse(self)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> WebhookDelivery:
        """Get a webhook delivery

        One event queued for one endpoint, as its endpoint's deliveries list it: where it is in its
        retry cycle and the last answer."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/webhooks/deliveries/{id}",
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
        return decode_response(response, WebhookDelivery)

    def resend(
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
        """Resend a webhook delivery

        Sends the event to the same endpoint again, now, as the same delivery (then `manual`).
        Attempt numbers continue from the last; an ended delivery gets a fresh retry budget. Refused
        while the endpoint is disabled or the delivery is being sent.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/webhooks/deliveries/{id}/resend",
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


class WebhooksDeliveriesWithRawResponse:
    """The methods of :class:`WebhooksDeliveries`, returning an :class:`APIResponse`."""

    def __init__(self, resource: WebhooksDeliveries) -> None:
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.resend = to_raw_response_wrapper(resource.resend)
