# this file is @generated
"""Coupons API."""

from __future__ import annotations

import builtins
import typing as t
from datetime import datetime

from .. import models as _models
from ..models import (
    CheckCoupon,
    Coupon,
    CouponAppliesTo,
    CouponAppliesToPatch,
    CouponCheck,
    CouponDiscount,
    CouponEligibility,
    CouponList,
    CouponStatus,
    CreateCoupon,
    DurationInput,
    Order,
    OrderLiteral,
    UpdateCoupon,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCouponsListPage,
    CouponsListPage,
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
        CouponAppliesToParam,
        CouponAppliesToPatchParam,
        CouponDiscountParam,
        CouponEligibilityParam,
        DurationInputParam,
    )


class AsyncCoupons(ApiBaseAsync):
    """Coupons API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCouponsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCouponsWithRawResponse(self)

    def list(
        self,
        *,
        status: builtins.list[CouponStatus] | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Coupon, AsyncCouponsListPage]:
        """List coupons

        The tenant's coupons newest first unless `order=asc`, paged by cursor: every coupon not
        archived, or those of `status`.

        :param status: Only the coupons in one of these statuses (repeat the parameter for several); every coupon not archived when left out.
        :param include_archived: The archived coupons too; refused with `status`, which lists `archived` itself.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> CouponList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/coupons",
                    query_params=serialize_query_params(
                        {
                            "status": status,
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
            return decode_response(response, CouponList)

        paging = CursorPaging[CouponList, Coupon](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(lambda: AsyncCouponsListPage._first(fetch, after, paging))

    async def create(
        self,
        *,
        code: str,
        applies_to: CouponAppliesTo | CouponAppliesToParam | None = None,
        description: str | None | Unset = UNSET,
        discount: CouponDiscount | CouponDiscountParam | None | Unset = UNSET,
        duration: DurationInput | DurationInputParam | None | Unset = UNSET,
        eligibility: CouponEligibility | CouponEligibilityParam | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        redemption_limit: int | None | Unset = UNSET,
        reusable: bool | None = None,
        valid_from: datetime | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Create a coupon

        Creates an enabled coupon giving either a `discount` (or promotional credit) or a catalog
        `offer`, never both. A code a live coupon holds, ignoring case, is refused
        (`409 code_taken`). Promotional credit takes no duration and is never `reusable`; an offer
        takes no duration or add-ons, and is not `reusable` when it gives credit.

        :param applies_to: The plans and add-ons it may be redeemed with; anything when left out. A coupon giving an offer is scoped to plans only.
        :param code: 1 to 64 ASCII letters, digits, `-` or `_`, unique among live coupons ignoring case.
        :param discount: Its own discount or promotional credit.
        :param duration: With a discount: `forever` when left out, else `months`. Promotional credit and a coupon giving an offer take none.
        :param eligibility: Who may redeem it; anyone with the code when left out.
        :param expires_at: Not redeemable from then on.
        :param offer: The catalog offer it gives, by code or id: live, not archived.
        :param redemption_limit: How many subscriptions may redeem it, 1 at least; no limit when left out.
        :param reusable: Never on promotional credit, nor on a coupon giving an offer that gives credit.
        :param valid_from: Not redeemable before; before `expires_at` when both are sent.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCoupon(
                        applies_to=applies_to,
                        code=code,
                        description=description,
                        discount=discount,
                        duration=duration,
                        eligibility=eligibility,
                        expires_at=expires_at,
                        offer=offer,
                        redemption_limit=redemption_limit,
                        reusable=reusable,
                        valid_from=valid_from,
                    ),
                    CreateCoupon,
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
        return decode_response(response, Coupon)

    async def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Get a coupon

        By id, or by code: the live coupon of that code, else the newest archived one."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/coupons/{id_or_code}",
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
        return decode_response(response, Coupon)

    async def update(
        self,
        id_or_code: str,
        *,
        applies_to: CouponAppliesToPatch
        | CouponAppliesToPatchParam
        | None
        | Unset = UNSET,
        description: str | None | Unset = UNSET,
        discount: CouponDiscount | CouponDiscountParam | None | Unset = UNSET,
        duration: DurationInput | DurationInputParam | None | Unset = UNSET,
        eligibility: CouponEligibility | CouponEligibilityParam | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        valid_from: datetime | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Update a coupon

        A JSON merge patch. The code, the redemption limit and `reusable` never change, nor does what
        a coupon gives: a discount of its own (changed, it reaches later redemptions only, and is
        refused while an open quote offers the coupon) or a catalog offer (another reaches later
        redemptions only).

        :param duration: `forever` or `months`; past redemptions keep theirs.
        :param offer: The catalog offer it gives from its next redemption, by code or id; past redemptions keep what they were given."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/coupons/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateCoupon(
                        applies_to=applies_to,
                        description=description,
                        discount=discount,
                        duration=duration,
                        eligibility=eligibility,
                        expires_at=expires_at,
                        offer=offer,
                        valid_from=valid_from,
                    ),
                    UpdateCoupon,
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
        return decode_response(response, Coupon)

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
    ) -> Coupon:
        """Archive a coupon

        It can no longer be redeemed, and its code is free for a new coupon; its redemptions keep
        what they were given.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/archive",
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
        return decode_response(response, Coupon)

    async def check(
        self,
        id_or_code: str,
        *,
        add_ons: builtins.list[str] | None = None,
        currency: str | None | Unset = UNSET,
        customer: str | None | Unset = UNSET,
        option: str | None | Unset = UNSET,
        plan: str | None | Unset = UNSET,
        subscription: str | None | Unset = UNSET,
        version: int | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CouponCheck:
        """Check a code

        Whether the code would be redeemed now, and what it would give; nothing is written or held.
        Checked on a running `subscription`, a new subscription of a `plan`, or the code alone, with
        the `customer`'s eligibility if sent. Always `200` for a well-formed request, even
        for an unknown code (`valid: false`, `not_found`).

        :param add_ons: The add-ons bought with it, by code or id.
        :param currency: ISO 4217; with `plan`, the currency the subscription would be sold in when left out.
        :param customer: The customer redeeming it, by id or external id: its eligibility and its past redemptions are checked.
        :param option: With `plan`: the option sold, by alias.
        :param plan: The plan of a new subscription, by code or id.
        :param subscription: A running subscription it would be redeemed on, by id or external id; its customer, plan, currency and add-ons are the subscription's.
        :param version: With `plan`: a published version's number; the active one when left out."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/check",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    CheckCoupon(
                        add_ons=add_ons,
                        currency=currency,
                        customer=customer,
                        option=option,
                        plan=plan,
                        subscription=subscription,
                        version=version,
                    ),
                    CheckCoupon,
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
        return decode_response(response, CouponCheck)

    async def disable(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Disable a coupon

        Not redeemable until enabled again; its redemptions keep what they were given.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/disable",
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
        return decode_response(response, Coupon)

    async def enable(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Enable a coupon

        Redeemable again, unless it is expired, used up or archived. Enabling an enabled coupon
        changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/enable",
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
        return decode_response(response, Coupon)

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
    ) -> Coupon:
        """Unarchive a coupon

        Refused while a live coupon holds its code.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/unarchive",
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
        return decode_response(response, Coupon)


class AsyncCouponsWithRawResponse:
    """The methods of :class:`AsyncCoupons`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCoupons) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.archive = async_to_raw_response_wrapper(resource.archive)
        self.check = async_to_raw_response_wrapper(resource.check)
        self.disable = async_to_raw_response_wrapper(resource.disable)
        self.enable = async_to_raw_response_wrapper(resource.enable)
        self.unarchive = async_to_raw_response_wrapper(resource.unarchive)


class Coupons(ApiBaseSync):
    """Coupons API."""

    @property
    def with_raw_response(self) -> CouponsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CouponsWithRawResponse(self)

    def list(
        self,
        *,
        status: builtins.list[CouponStatus] | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CouponsListPage:
        """List coupons

        The tenant's coupons newest first unless `order=asc`, paged by cursor: every coupon not
        archived, or those of `status`.

        :param status: Only the coupons in one of these statuses (repeat the parameter for several); every coupon not archived when left out.
        :param include_archived: The archived coupons too; refused with `status`, which lists `archived` itself.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> CouponList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/coupons",
                    query_params=serialize_query_params(
                        {
                            "status": status,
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
            return decode_response(response, CouponList)

        paging = CursorPaging[CouponList, Coupon](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CouponsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        code: str,
        applies_to: CouponAppliesTo | CouponAppliesToParam | None = None,
        description: str | None | Unset = UNSET,
        discount: CouponDiscount | CouponDiscountParam | None | Unset = UNSET,
        duration: DurationInput | DurationInputParam | None | Unset = UNSET,
        eligibility: CouponEligibility | CouponEligibilityParam | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        redemption_limit: int | None | Unset = UNSET,
        reusable: bool | None = None,
        valid_from: datetime | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Create a coupon

        Creates an enabled coupon giving either a `discount` (or promotional credit) or a catalog
        `offer`, never both. A code a live coupon holds, ignoring case, is refused
        (`409 code_taken`). Promotional credit takes no duration and is never `reusable`; an offer
        takes no duration or add-ons, and is not `reusable` when it gives credit.

        :param applies_to: The plans and add-ons it may be redeemed with; anything when left out. A coupon giving an offer is scoped to plans only.
        :param code: 1 to 64 ASCII letters, digits, `-` or `_`, unique among live coupons ignoring case.
        :param discount: Its own discount or promotional credit.
        :param duration: With a discount: `forever` when left out, else `months`. Promotional credit and a coupon giving an offer take none.
        :param eligibility: Who may redeem it; anyone with the code when left out.
        :param expires_at: Not redeemable from then on.
        :param offer: The catalog offer it gives, by code or id: live, not archived.
        :param redemption_limit: How many subscriptions may redeem it, 1 at least; no limit when left out.
        :param reusable: Never on promotional credit, nor on a coupon giving an offer that gives credit.
        :param valid_from: Not redeemable before; before `expires_at` when both are sent.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCoupon(
                        applies_to=applies_to,
                        code=code,
                        description=description,
                        discount=discount,
                        duration=duration,
                        eligibility=eligibility,
                        expires_at=expires_at,
                        offer=offer,
                        redemption_limit=redemption_limit,
                        reusable=reusable,
                        valid_from=valid_from,
                    ),
                    CreateCoupon,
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
        return decode_response(response, Coupon)

    def retrieve(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Get a coupon

        By id, or by code: the live coupon of that code, else the newest archived one."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/coupons/{id_or_code}",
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
        return decode_response(response, Coupon)

    def update(
        self,
        id_or_code: str,
        *,
        applies_to: CouponAppliesToPatch
        | CouponAppliesToPatchParam
        | None
        | Unset = UNSET,
        description: str | None | Unset = UNSET,
        discount: CouponDiscount | CouponDiscountParam | None | Unset = UNSET,
        duration: DurationInput | DurationInputParam | None | Unset = UNSET,
        eligibility: CouponEligibility | CouponEligibilityParam | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        offer: str | None | Unset = UNSET,
        valid_from: datetime | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Update a coupon

        A JSON merge patch. The code, the redemption limit and `reusable` never change, nor does what
        a coupon gives: a discount of its own (changed, it reaches later redemptions only, and is
        refused while an open quote offers the coupon) or a catalog offer (another reaches later
        redemptions only).

        :param duration: `forever` or `months`; past redemptions keep theirs.
        :param offer: The catalog offer it gives from its next redemption, by code or id; past redemptions keep what they were given."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/coupons/{id_or_code}",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    UpdateCoupon(
                        applies_to=applies_to,
                        description=description,
                        discount=discount,
                        duration=duration,
                        eligibility=eligibility,
                        expires_at=expires_at,
                        offer=offer,
                        valid_from=valid_from,
                    ),
                    UpdateCoupon,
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
        return decode_response(response, Coupon)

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
    ) -> Coupon:
        """Archive a coupon

        It can no longer be redeemed, and its code is free for a new coupon; its redemptions keep
        what they were given.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/archive",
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
        return decode_response(response, Coupon)

    def check(
        self,
        id_or_code: str,
        *,
        add_ons: builtins.list[str] | None = None,
        currency: str | None | Unset = UNSET,
        customer: str | None | Unset = UNSET,
        option: str | None | Unset = UNSET,
        plan: str | None | Unset = UNSET,
        subscription: str | None | Unset = UNSET,
        version: int | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CouponCheck:
        """Check a code

        Whether the code would be redeemed now, and what it would give; nothing is written or held.
        Checked on a running `subscription`, a new subscription of a `plan`, or the code alone, with
        the `customer`'s eligibility if sent. Always `200` for a well-formed request, even
        for an unknown code (`valid: false`, `not_found`).

        :param add_ons: The add-ons bought with it, by code or id.
        :param currency: ISO 4217; with `plan`, the currency the subscription would be sold in when left out.
        :param customer: The customer redeeming it, by id or external id: its eligibility and its past redemptions are checked.
        :param option: With `plan`: the option sold, by alias.
        :param plan: The plan of a new subscription, by code or id.
        :param subscription: A running subscription it would be redeemed on, by id or external id; its customer, plan, currency and add-ons are the subscription's.
        :param version: With `plan`: a published version's number; the active one when left out."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/check",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    CheckCoupon(
                        add_ons=add_ons,
                        currency=currency,
                        customer=customer,
                        option=option,
                        plan=plan,
                        subscription=subscription,
                        version=version,
                    ),
                    CheckCoupon,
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
        return decode_response(response, CouponCheck)

    def disable(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Disable a coupon

        Not redeemable until enabled again; its redemptions keep what they were given.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/disable",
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
        return decode_response(response, Coupon)

    def enable(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Coupon:
        """Enable a coupon

        Redeemable again, unless it is expired, used up or archived. Enabling an enabled coupon
        changes nothing.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/enable",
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
        return decode_response(response, Coupon)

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
    ) -> Coupon:
        """Unarchive a coupon

        Refused while a live coupon holds its code.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/coupons/{id_or_code}/unarchive",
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
        return decode_response(response, Coupon)


class CouponsWithRawResponse:
    """The methods of :class:`Coupons`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Coupons) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.archive = to_raw_response_wrapper(resource.archive)
        self.check = to_raw_response_wrapper(resource.check)
        self.disable = to_raw_response_wrapper(resource.disable)
        self.enable = to_raw_response_wrapper(resource.enable)
        self.unarchive = to_raw_response_wrapper(resource.unarchive)
