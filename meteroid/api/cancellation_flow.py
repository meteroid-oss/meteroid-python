# this file is @generated
"""Cancellation flow API."""

from __future__ import annotations

import functools
import typing as t

from .. import models as _models
from ..models import (
    CancellationConfirmed,
    CancellationReasonInput,
    CancellationReasonRecorded,
    CancellationSession,
    RetentionOfferAccepted,
    RetentionSettings,
    UpdateRetentionSettings,
)
from ..serialization import UNSET, Unset, to_json_value
from ._response import async_to_raw_response_wrapper, to_raw_response_wrapper
from .cancellation_flow_retention_offers import (
    AsyncCancellationFlowRetentionOffers,
    AsyncCancellationFlowRetentionOffersWithRawResponse,
    CancellationFlowRetentionOffers,
    CancellationFlowRetentionOffersWithRawResponse,
)
from .cancellation_flow_retention_reasons import (
    AsyncCancellationFlowRetentionReasons,
    AsyncCancellationFlowRetentionReasonsWithRawResponse,
    CancellationFlowRetentionReasons,
    CancellationFlowRetentionReasonsWithRawResponse,
)
from .common import (
    ApiBaseAsync,
    ApiBaseSync,
    ApiRequest,
    Timeout,
    decode_response,
    header_value,
)

if t.TYPE_CHECKING:
    pass


class AsyncCancellationFlow(ApiBaseAsync):
    """Cancellation flow API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCancellationFlowWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCancellationFlowWithRawResponse(self)

    @functools.cached_property
    def retention_offers(self) -> AsyncCancellationFlowRetentionOffers:
        """The retention offers API."""
        return AsyncCancellationFlowRetentionOffers(self._cfg, self._httpx_client)

    @functools.cached_property
    def retention_reasons(self) -> AsyncCancellationFlowRetentionReasons:
        """The retention reasons API."""
        return AsyncCancellationFlowRetentionReasons(self._cfg, self._httpx_client)

    async def accept_offer(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferAccepted:
        """Accept the retention offer

        Plan feature.

        Applies the offer presented for the session's reason and closes the session; the subscription
        stays.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/cancellation-sessions/{id}/accept",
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
        return decode_response(response, RetentionOfferAccepted)

    async def confirm(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CancellationConfirmed:
        """Confirm the cancellation

        Plan feature.

        Cancels the subscription at the end of its period and closes the session with the reason
        given.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/cancellation-sessions/{id}/confirm",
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
        return decode_response(response, CancellationConfirmed)

    async def submit_reason(
        self,
        id: str,
        *,
        reason: str,
        comment: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CancellationReasonRecorded:
        """Submit a cancellation reason

        Plan feature.

        Records why the customer is leaving and returns the offer configured for that reason, when the
        customer may be given it.

        :param comment: What the customer wrote, at most 2000 characters.
        :param reason: One of the session's `reasons`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/cancellation-sessions/{id}/reason",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CancellationReasonInput(
                        comment=comment,
                        reason=reason,
                    ),
                    CancellationReasonInput,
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
        return decode_response(response, CancellationReasonRecorded)

    async def retrieve_settings(
        self,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionSettings:
        """Get the cancel flow's settings

        Plan feature.

        Whether the flow runs, and how long a customer offered to stay waits for another offer."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-settings",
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
        return decode_response(response, RetentionSettings)

    async def update_settings(
        self,
        *,
        enabled: bool | None | Unset = UNSET,
        offer_cooldown_days: int | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionSettings:
        """Update the cancel flow's settings

        Plan feature.

        A merge patch. Turning the flow on, or changing the cooldown while it may run, needs the flow
        in your plan; turning it off never does.

        :param enabled: Turning the flow on needs it in your plan; turning it off never does.
        :param offer_cooldown_days: 0 to 3650."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/retention-settings",
                json_body=to_json_value(
                    UpdateRetentionSettings(
                        enabled=enabled,
                        offer_cooldown_days=offer_cooldown_days,
                    ),
                    UpdateRetentionSettings,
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
        return decode_response(response, RetentionSettings)

    async def start(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CancellationSession:
        """Start a cancellation flow

        Plan feature.

        Opens a cancellation session for the subscription and returns the reasons to ask for. When
        `enabled` is false, there is no flow to run: cancel the subscription directly.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/cancellation-flow",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, CancellationSession)


class AsyncCancellationFlowWithRawResponse:
    """The methods of :class:`AsyncCancellationFlow`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCancellationFlow) -> None:
        self._resource = resource
        self.accept_offer = async_to_raw_response_wrapper(resource.accept_offer)
        self.confirm = async_to_raw_response_wrapper(resource.confirm)
        self.submit_reason = async_to_raw_response_wrapper(resource.submit_reason)
        self.retrieve_settings = async_to_raw_response_wrapper(
            resource.retrieve_settings
        )
        self.update_settings = async_to_raw_response_wrapper(resource.update_settings)
        self.start = async_to_raw_response_wrapper(resource.start)

    @property
    def retention_offers(self) -> AsyncCancellationFlowRetentionOffersWithRawResponse:
        """The retention offers API."""
        return AsyncCancellationFlowRetentionOffersWithRawResponse(
            self._resource.retention_offers
        )

    @property
    def retention_reasons(self) -> AsyncCancellationFlowRetentionReasonsWithRawResponse:
        """The retention reasons API."""
        return AsyncCancellationFlowRetentionReasonsWithRawResponse(
            self._resource.retention_reasons
        )


class CancellationFlow(ApiBaseSync):
    """Cancellation flow API."""

    @property
    def with_raw_response(self) -> CancellationFlowWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CancellationFlowWithRawResponse(self)

    @functools.cached_property
    def retention_offers(self) -> CancellationFlowRetentionOffers:
        """The retention offers API."""
        return CancellationFlowRetentionOffers(self._cfg, self._httpx_client)

    @functools.cached_property
    def retention_reasons(self) -> CancellationFlowRetentionReasons:
        """The retention reasons API."""
        return CancellationFlowRetentionReasons(self._cfg, self._httpx_client)

    def accept_offer(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferAccepted:
        """Accept the retention offer

        Plan feature.

        Applies the offer presented for the session's reason and closes the session; the subscription
        stays.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/cancellation-sessions/{id}/accept",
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
        return decode_response(response, RetentionOfferAccepted)

    def confirm(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CancellationConfirmed:
        """Confirm the cancellation

        Plan feature.

        Cancels the subscription at the end of its period and closes the session with the reason
        given.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/cancellation-sessions/{id}/confirm",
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
        return decode_response(response, CancellationConfirmed)

    def submit_reason(
        self,
        id: str,
        *,
        reason: str,
        comment: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CancellationReasonRecorded:
        """Submit a cancellation reason

        Plan feature.

        Records why the customer is leaving and returns the offer configured for that reason, when the
        customer may be given it.

        :param comment: What the customer wrote, at most 2000 characters.
        :param reason: One of the session's `reasons`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/cancellation-sessions/{id}/reason",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CancellationReasonInput(
                        comment=comment,
                        reason=reason,
                    ),
                    CancellationReasonInput,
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
        return decode_response(response, CancellationReasonRecorded)

    def retrieve_settings(
        self,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionSettings:
        """Get the cancel flow's settings

        Plan feature.

        Whether the flow runs, and how long a customer offered to stay waits for another offer."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-settings",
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
        return decode_response(response, RetentionSettings)

    def update_settings(
        self,
        *,
        enabled: bool | None | Unset = UNSET,
        offer_cooldown_days: int | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionSettings:
        """Update the cancel flow's settings

        Plan feature.

        A merge patch. Turning the flow on, or changing the cooldown while it may run, needs the flow
        in your plan; turning it off never does.

        :param enabled: Turning the flow on needs it in your plan; turning it off never does.
        :param offer_cooldown_days: 0 to 3650."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/retention-settings",
                json_body=to_json_value(
                    UpdateRetentionSettings(
                        enabled=enabled,
                        offer_cooldown_days=offer_cooldown_days,
                    ),
                    UpdateRetentionSettings,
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
        return decode_response(response, RetentionSettings)

    def start(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CancellationSession:
        """Start a cancellation flow

        Plan feature.

        Opens a cancellation session for the subscription and returns the reasons to ask for. When
        `enabled` is false, there is no flow to run: cancel the subscription directly.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/cancellation-flow",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, CancellationSession)


class CancellationFlowWithRawResponse:
    """The methods of :class:`CancellationFlow`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CancellationFlow) -> None:
        self._resource = resource
        self.accept_offer = to_raw_response_wrapper(resource.accept_offer)
        self.confirm = to_raw_response_wrapper(resource.confirm)
        self.submit_reason = to_raw_response_wrapper(resource.submit_reason)
        self.retrieve_settings = to_raw_response_wrapper(resource.retrieve_settings)
        self.update_settings = to_raw_response_wrapper(resource.update_settings)
        self.start = to_raw_response_wrapper(resource.start)

    @property
    def retention_offers(self) -> CancellationFlowRetentionOffersWithRawResponse:
        """The retention offers API."""
        return CancellationFlowRetentionOffersWithRawResponse(
            self._resource.retention_offers
        )

    @property
    def retention_reasons(self) -> CancellationFlowRetentionReasonsWithRawResponse:
        """The retention reasons API."""
        return CancellationFlowRetentionReasonsWithRawResponse(
            self._resource.retention_reasons
        )
