# this file is @generated
"""Cancellation flow retention reasons API."""

from __future__ import annotations

import builtins
import typing as t

from .. import models as _models
from ..models import (
    CreateRetentionReason,
    ReorderRetentionReasons,
    RetentionReason,
    RetentionReasonList,
    UpdateRetentionReason,
)
from ..serialization import UNSET, Unset, to_json_value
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
    pass


class AsyncCancellationFlowRetentionReasons(ApiBaseAsync):
    """Cancellation flow retention reasons API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCancellationFlowRetentionReasonsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCancellationFlowRetentionReasonsWithRawResponse(self)

    async def list(
        self,
        *,
        include_archived: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReasonList:
        """List retention reasons

        Plan feature.

        The reasons the cancel flow asks, in its order; the archived too, after them, with
        `include_archived=true`.

        :param include_archived: The archived too, after the live; false by default."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-reasons",
                query_params=serialize_query_params(
                    {
                        "include_archived": include_archived,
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
        return decode_response(response, RetentionReasonList)

    async def create(
        self,
        *,
        label: str,
        offer: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReason:
        """Create a retention reason

        Plan feature.

        A reason the cancel flow asks, last in its order, with the offer it makes for it.

        :param label: 1 to 120 characters.
        :param offer: A live retention offer, by its id (`rofr_…`); none: the customer confirms the cancellation.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-reasons",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateRetentionReason(
                        label=label,
                        offer=offer,
                    ),
                    CreateRetentionReason,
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
        return decode_response(response, RetentionReason)

    async def reorder(
        self,
        *,
        ids: builtins.list[str],
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReasonList:
        """Reorder retention reasons

        Plan feature.

        Sets the order the flow asks its live reasons in: every live reason, each once.

        :param ids: The ids of all the live reasons, each once.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-reasons/reorder",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ReorderRetentionReasons(
                        ids=ids,
                    ),
                    ReorderRetentionReasons,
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
        return decode_response(response, RetentionReasonList)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReason:
        """Get a retention reason

        Plan feature.

        A reason of the cancel flow, archived or not."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-reasons/{id}",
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
        return decode_response(response, RetentionReason)

    async def update(
        self,
        id: str,
        *,
        label: str | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReason:
        """Update a retention reason

        Plan feature.

        A merge patch of a live reason: its label, or the offer made for it."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/retention-reasons/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateRetentionReason(
                        label=label,
                        offer=offer,
                    ),
                    UpdateRetentionReason,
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
        return decode_response(response, RetentionReason)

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
    ) -> RetentionReason:
        """Archive a retention reason

        Plan feature.

        The flow asks it no more; the sessions that recorded it keep it. Repeating it changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-reasons/{id}/archive",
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
        return decode_response(response, RetentionReason)


class AsyncCancellationFlowRetentionReasonsWithRawResponse:
    """The methods of :class:`AsyncCancellationFlowRetentionReasons`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCancellationFlowRetentionReasons) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.reorder = async_to_raw_response_wrapper(resource.reorder)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)


class CancellationFlowRetentionReasons(ApiBaseSync):
    """Cancellation flow retention reasons API."""

    @property
    def with_raw_response(self) -> CancellationFlowRetentionReasonsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CancellationFlowRetentionReasonsWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReasonList:
        """List retention reasons

        Plan feature.

        The reasons the cancel flow asks, in its order; the archived too, after them, with
        `include_archived=true`.

        :param include_archived: The archived too, after the live; false by default."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-reasons",
                query_params=serialize_query_params(
                    {
                        "include_archived": include_archived,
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
        return decode_response(response, RetentionReasonList)

    def create(
        self,
        *,
        label: str,
        offer: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReason:
        """Create a retention reason

        Plan feature.

        A reason the cancel flow asks, last in its order, with the offer it makes for it.

        :param label: 1 to 120 characters.
        :param offer: A live retention offer, by its id (`rofr_…`); none: the customer confirms the cancellation.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-reasons",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateRetentionReason(
                        label=label,
                        offer=offer,
                    ),
                    CreateRetentionReason,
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
        return decode_response(response, RetentionReason)

    def reorder(
        self,
        *,
        ids: builtins.list[str],
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReasonList:
        """Reorder retention reasons

        Plan feature.

        Sets the order the flow asks its live reasons in: every live reason, each once.

        :param ids: The ids of all the live reasons, each once.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-reasons/reorder",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ReorderRetentionReasons(
                        ids=ids,
                    ),
                    ReorderRetentionReasons,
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
        return decode_response(response, RetentionReasonList)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReason:
        """Get a retention reason

        Plan feature.

        A reason of the cancel flow, archived or not."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-reasons/{id}",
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
        return decode_response(response, RetentionReason)

    def update(
        self,
        id: str,
        *,
        label: str | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionReason:
        """Update a retention reason

        Plan feature.

        A merge patch of a live reason: its label, or the offer made for it."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/retention-reasons/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateRetentionReason(
                        label=label,
                        offer=offer,
                    ),
                    UpdateRetentionReason,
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
        return decode_response(response, RetentionReason)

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
    ) -> RetentionReason:
        """Archive a retention reason

        Plan feature.

        The flow asks it no more; the sessions that recorded it keep it. Repeating it changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-reasons/{id}/archive",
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
        return decode_response(response, RetentionReason)


class CancellationFlowRetentionReasonsWithRawResponse:
    """The methods of :class:`CancellationFlowRetentionReasons`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CancellationFlowRetentionReasons) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.reorder = to_raw_response_wrapper(resource.reorder)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
