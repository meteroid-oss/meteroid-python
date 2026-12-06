# this file is @generated
"""Offers API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    CreateOffer,
    Offer,
    OfferEligibility,
    OfferGrantInput,
    OfferList,
    OfferTrialInput,
    OfferTrialPatch,
    Order,
    OrderLiteral,
    UpdateOffer,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncOffersListPage,
    OffersListPage,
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
        OfferEligibilityParam,
        OfferGrantInputParam,
        OfferTrialInputParam,
        OfferTrialPatchParam,
    )


class AsyncOffers(ApiBaseAsync):
    """Offers API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncOffersWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncOffersWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Offer, AsyncOffersListPage]:
        """List offers

        Plan feature.

        The catalog's offers, newest first unless `order=asc`. A plan's own start offer is not
        listed.

        :param include_archived: Archived offers too; false by default.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> OfferList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/offers",
                    query_params=serialize_query_params(
                        {
                            "include_archived": include_archived,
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
            return decode_response(response, OfferList)

        paging = CursorPaging[OfferList, Offer](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(lambda: AsyncOffersListPage._first(fetch, after, paging))

    async def create(
        self,
        *,
        name: str,
        code: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        eligibility: OfferEligibility | OfferEligibilityParam | None | Unset = UNSET,
        grants: t.Sequence[OfferGrantInput | OfferGrantInputParam] | None = None,
        trial: OfferTrialInput | OfferTrialInputParam | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Create an offer

        Plan feature.

        A catalog offer: a trial, grants or both, given at a subscription's creation (`offer`), as a
        plan's start offer, by a coupon's code or to a running subscription.

        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param description: 1,000 characters at most.
        :param eligibility: `{"once_per": "offer"}` when left out.
        :param grants: 50 at most. An offer gives a trial, grants or both.
        :param name: 1 to 200 characters.
        :param trial: Left out, the offer gives its grants only.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/offers",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateOffer(
                        code=code,
                        description=description,
                        eligibility=eligibility,
                        grants=grants,
                        name=name,
                        trial=trial,
                    ),
                    CreateOffer,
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
        return decode_response(response, Offer)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Get an offer

        Plan feature.

        A catalog offer, or a plan's or a discount coupon's own (`catalog: false`)."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/offers/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Offer)

    async def update(
        self,
        id_or_code: str,
        *,
        description: str | None | Unset = UNSET,
        eligibility: OfferEligibility | OfferEligibilityParam | None | Unset = UNSET,
        grants: t.Sequence[OfferGrantInput | OfferGrantInputParam]
        | None
        | Unset = UNSET,
        name: str | None | Unset = UNSET,
        trial: OfferTrialPatch | OfferTrialPatchParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Update an offer

        Plan feature.

        A merge patch of a catalog offer; `grants` sent replaces them all. Subscriptions given it keep
        what they were given; those given it later get the new terms. A plan's own start offer is
        edited on its plan."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/offers/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateOffer(
                        description=description,
                        eligibility=eligibility,
                        grants=grants,
                        name=name,
                        trial=trial,
                    ),
                    UpdateOffer,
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
        return decode_response(response, Offer)

    async def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Archive an offer

        Plan feature.

        It is given no more, nor any plan's start offer (those plans then have none); its coupons'
        codes are refused until it is unarchived; subscriptions given it keep what they were given.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/offers/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Offer)

    async def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Unarchive an offer

        Plan feature.

        It is given again and its coupons' codes redeem it again; plans that named it before it was
        archived do not name it again.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/offers/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Offer)


class AsyncOffersWithRawResponse:
    """The methods of :class:`AsyncOffers`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncOffers) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class Offers(ApiBaseSync):
    """Offers API."""

    @property
    def with_raw_response(self) -> OffersWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return OffersWithRawResponse(self)

    def list(
        self,
        *,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> OffersListPage:
        """List offers

        Plan feature.

        The catalog's offers, newest first unless `order=asc`. A plan's own start offer is not
        listed.

        :param include_archived: Archived offers too; false by default.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> OfferList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/offers",
                    query_params=serialize_query_params(
                        {
                            "include_archived": include_archived,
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
            return decode_response(response, OfferList)

        paging = CursorPaging[OfferList, Offer](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return OffersListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        name: str,
        code: str | None | Unset = UNSET,
        description: str | None | Unset = UNSET,
        eligibility: OfferEligibility | OfferEligibilityParam | None | Unset = UNSET,
        grants: t.Sequence[OfferGrantInput | OfferGrantInputParam] | None = None,
        trial: OfferTrialInput | OfferTrialInputParam | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Create an offer

        Plan feature.

        A catalog offer: a trial, grants or both, given at a subscription's creation (`offer`), as a
        plan's start offer, by a coupon's code or to a running subscription.

        :param code: Unique per tenant, immutable; the name's slug when left out.
        :param description: 1,000 characters at most.
        :param eligibility: `{"once_per": "offer"}` when left out.
        :param grants: 50 at most. An offer gives a trial, grants or both.
        :param name: 1 to 200 characters.
        :param trial: Left out, the offer gives its grants only.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/offers",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateOffer(
                        code=code,
                        description=description,
                        eligibility=eligibility,
                        grants=grants,
                        name=name,
                        trial=trial,
                    ),
                    CreateOffer,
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
        return decode_response(response, Offer)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Get an offer

        Plan feature.

        A catalog offer, or a plan's or a discount coupon's own (`catalog: false`)."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/offers/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Offer)

    def update(
        self,
        id_or_code: str,
        *,
        description: str | None | Unset = UNSET,
        eligibility: OfferEligibility | OfferEligibilityParam | None | Unset = UNSET,
        grants: t.Sequence[OfferGrantInput | OfferGrantInputParam]
        | None
        | Unset = UNSET,
        name: str | None | Unset = UNSET,
        trial: OfferTrialPatch | OfferTrialPatchParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Update an offer

        Plan feature.

        A merge patch of a catalog offer; `grants` sent replaces them all. Subscriptions given it keep
        what they were given; those given it later get the new terms. A plan's own start offer is
        edited on its plan."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/offers/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateOffer(
                        description=description,
                        eligibility=eligibility,
                        grants=grants,
                        name=name,
                        trial=trial,
                    ),
                    UpdateOffer,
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
        return decode_response(response, Offer)

    def archive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Archive an offer

        Plan feature.

        It is given no more, nor any plan's start offer (those plans then have none); its coupons'
        codes are refused until it is unarchived; subscriptions given it keep what they were given.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/offers/{id_or_code}/archive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Offer)

    def unarchive(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Offer:
        """Unarchive an offer

        Plan feature.

        It is given again and its coupons' codes redeem it again; plans that named it before it was
        archived do not name it again.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/offers/{id_or_code}/unarchive",
                path_params={
                    "id_or_code": id_or_code,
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
        return decode_response(response, Offer)


class OffersWithRawResponse:
    """The methods of :class:`Offers`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Offers) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
