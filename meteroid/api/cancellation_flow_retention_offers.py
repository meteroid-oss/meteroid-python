# this file is @generated
"""Cancellation flow retention offers API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    CreateRetentionOffer,
    RetentionOfferDefinition,
    RetentionOfferKindInput,
    RetentionOfferKindInputLiteral,
    RetentionOfferList,
    UpdateRetentionOffer,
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


class AsyncCancellationFlowRetentionOffers(ApiBaseAsync):
    """Cancellation flow retention offers API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCancellationFlowRetentionOffersWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCancellationFlowRetentionOffersWithRawResponse(self)

    async def list(
        self,
        *,
        include_archived: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferList:
        """List retention offers

        Plan feature.

        The offers the cancel flow can make, newest first; the archived too with
        `include_archived=true`.

        :param include_archived: The archived too, after the live; false by default."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-offers",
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
        return decode_response(response, RetentionOfferList)

    async def create(
        self,
        *,
        kind: RetentionOfferKindInput | RetentionOfferKindInputLiteral,
        title: str,
        coupon: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        option: str | None | Unset = UNSET,
        plan: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferDefinition:
        """Create a retention offer

        Plan feature.

        An offer the cancel flow makes for the reasons naming it: a discount coupon, a plan change, an
        offer of the catalog, or a call from the team.

        :param coupon: A discount coupon, live, by its id or its code.
        :param description: 1,000 characters at most; empty when left out.
        :param offer: An offer of the catalog, live, by its id or its code.
        :param option: An option of the plan shown and sold, by alias.
        :param plan: A plan with a published version, by its id or its code.
        :param title: 1 to 120 characters.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-offers",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateRetentionOffer(
                        coupon=coupon,
                        description=description,
                        kind=kind,
                        offer=offer,
                        option=option,
                        plan=plan,
                        title=title,
                    ),
                    CreateRetentionOffer,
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
        return decode_response(response, RetentionOfferDefinition)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferDefinition:
        """Get a retention offer

        Plan feature.

        An offer of the cancel flow, archived or not."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-offers/{id}",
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
        return decode_response(response, RetentionOfferDefinition)

    async def update(
        self,
        id: str,
        *,
        coupon: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        option: str | None | Unset = UNSET,
        plan: str | None | Unset = UNSET,
        title: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferDefinition:
        """Update a retention offer

        Plan feature.

        A merge patch of a live offer; its kind is fixed. The reasons naming it make it as edited."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/retention-offers/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateRetentionOffer(
                        coupon=coupon,
                        description=description,
                        offer=offer,
                        option=option,
                        plan=plan,
                        title=title,
                    ),
                    UpdateRetentionOffer,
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
        return decode_response(response, RetentionOfferDefinition)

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
    ) -> RetentionOfferDefinition:
        """Archive a retention offer

        Plan feature.

        The flow makes it no more: the reasons naming it make none. Repeating it changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-offers/{id}/archive",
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
        return decode_response(response, RetentionOfferDefinition)


class AsyncCancellationFlowRetentionOffersWithRawResponse:
    """The methods of :class:`AsyncCancellationFlowRetentionOffers`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCancellationFlowRetentionOffers) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)


class CancellationFlowRetentionOffers(ApiBaseSync):
    """Cancellation flow retention offers API."""

    @property
    def with_raw_response(self) -> CancellationFlowRetentionOffersWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CancellationFlowRetentionOffersWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferList:
        """List retention offers

        Plan feature.

        The offers the cancel flow can make, newest first; the archived too with
        `include_archived=true`.

        :param include_archived: The archived too, after the live; false by default."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-offers",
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
        return decode_response(response, RetentionOfferList)

    def create(
        self,
        *,
        kind: RetentionOfferKindInput | RetentionOfferKindInputLiteral,
        title: str,
        coupon: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        option: str | None | Unset = UNSET,
        plan: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferDefinition:
        """Create a retention offer

        Plan feature.

        An offer the cancel flow makes for the reasons naming it: a discount coupon, a plan change, an
        offer of the catalog, or a call from the team.

        :param coupon: A discount coupon, live, by its id or its code.
        :param description: 1,000 characters at most; empty when left out.
        :param offer: An offer of the catalog, live, by its id or its code.
        :param option: An option of the plan shown and sold, by alias.
        :param plan: A plan with a published version, by its id or its code.
        :param title: 1 to 120 characters.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-offers",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateRetentionOffer(
                        coupon=coupon,
                        description=description,
                        kind=kind,
                        offer=offer,
                        option=option,
                        plan=plan,
                        title=title,
                    ),
                    CreateRetentionOffer,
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
        return decode_response(response, RetentionOfferDefinition)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferDefinition:
        """Get a retention offer

        Plan feature.

        An offer of the cancel flow, archived or not."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/retention-offers/{id}",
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
        return decode_response(response, RetentionOfferDefinition)

    def update(
        self,
        id: str,
        *,
        coupon: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        option: str | None | Unset = UNSET,
        plan: str | None | Unset = UNSET,
        title: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> RetentionOfferDefinition:
        """Update a retention offer

        Plan feature.

        A merge patch of a live offer; its kind is fixed. The reasons naming it make it as edited."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/retention-offers/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    UpdateRetentionOffer(
                        coupon=coupon,
                        description=description,
                        offer=offer,
                        option=option,
                        plan=plan,
                        title=title,
                    ),
                    UpdateRetentionOffer,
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
        return decode_response(response, RetentionOfferDefinition)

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
    ) -> RetentionOfferDefinition:
        """Archive a retention offer

        Plan feature.

        The flow makes it no more: the reasons naming it make none. Repeating it changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/retention-offers/{id}/archive",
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
        return decode_response(response, RetentionOfferDefinition)


class CancellationFlowRetentionOffersWithRawResponse:
    """The methods of :class:`CancellationFlowRetentionOffers`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CancellationFlowRetentionOffers) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
