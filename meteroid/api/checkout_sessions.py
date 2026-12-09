# this file is @generated
"""Checkout sessions API."""

from __future__ import annotations

import builtins
import typing as t
from datetime import date
from decimal import Decimal

from .. import models as _models
from ..models import (
    AddOnPurchase,
    CheckoutSession,
    CheckoutSessionList,
    CheckoutStatus,
    CreateCharges,
    CreateCheckoutSession,
    InvoicingInput,
    Order,
    OrderLiteral,
    ResourceName,
    SubscriptionOfferInput,
    SubscriptionTrialInput,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncCheckoutSessionsListPage,
    CheckoutSessionsListPage,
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
        AddOnPurchaseParam,
        CreateChargesParam,
        InvoicingInputParam,
        ResourceNameParam,
        SubscriptionOfferInputParam,
        SubscriptionTrialInputParam,
    )


class AsyncCheckoutSessions(ApiBaseAsync):
    """Checkout sessions API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncCheckoutSessionsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncCheckoutSessionsWithRawResponse(self)

    def list(
        self,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        customer: str | None = None,
        subscription: str | None = None,
        status: builtins.list[CheckoutStatus] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[CheckoutSession, AsyncCheckoutSessionsListPage]:
        """List checkout sessions

        The tenant's plan checkouts, newest first unless `order=asc`, paged by cursor, without their
        page (`url`, read on a single one). Top-up checkouts are not listed.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first.
        :param customer: The customer's id, or its external id.
        :param subscription: Only the sessions of this subscription, by id or external id: the one an `on_checkout` subscription was created with, or one that created it.
        :param status: Only the sessions in one of these statuses: repeat the parameter for several (`?status=created&status=awaiting_payment`)."""

        async def fetch(page_param: str | None) -> CheckoutSessionList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/checkout-sessions",
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
                            "order": order,
                            "customer": customer,
                            "subscription": subscription,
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
            return decode_response(response, CheckoutSessionList)

        paging = CursorPaging[CheckoutSessionList, CheckoutSession](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncCheckoutSessionsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        customer: str,
        plan: str,
        add_ons: t.Sequence[AddOnPurchase | AddOnPurchaseParam] | None = None,
        billing_day_anchor: int | None | Unset = UNSET,
        cancel_url: str | None | Unset = UNSET,
        charges: CreateCharges | CreateChargesParam | None = None,
        coupons: builtins.list[str] | None = None,
        currency: str | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        expires_in_hours: int | None | Unset = UNSET,
        invoicing: InvoicingInput | InvoicingInputParam | None = None,
        levels: dict[str, Decimal] | None = None,
        metadata: dict[str, t.Any] | None | Unset = UNSET,
        offer: SubscriptionOfferInput
        | SubscriptionOfferInputParam
        | None
        | Unset = UNSET,
        option: str | None | Unset = UNSET,
        quantities: dict[str, Decimal] | None = None,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        start_date: date | None | Unset = UNSET,
        success_url: str | None | Unset = UNSET,
        trial: SubscriptionTrialInput
        | SubscriptionTrialInputParam
        | None
        | Unset = UNSET,
        version: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSession:
        """Create a checkout session

        A hosted checkout of a plan for a customer, checked as `POST /subscriptions` checks a
        subscription. The customer pays on `url`, which creates the subscription. Expires in an hour
        unless `expires_in_hours` says otherwise.

        :param add_ons: Add-ons bought with it, 100 at most.
        :param billing_day_anchor: The day of the month periods start on, 1 to 31; the start date's when left out.
        :param cancel_url: Absolute http(s) URL offered to the customer to leave without paying.
        :param charges: How its charges differ from its plan's: prices overridden, charges added or left out.
        :param coupons: Coupons, by id (`cou_…`) or code, 20 at most, each checked at `/coupons/*` and redeemed when it is paid.
        :param currency: What it is sold in (ISO 4217): its customer's, another refused (no need to send it). A customer without one buys in the one sent, required unless the plan bills nothing, and takes it on with the session.
        :param customer: The customer's id, or its external id.
        :param end_date: The day the subscription stops renewing; it renews until cancelled when left out.
        :param expires_in_hours: Hours before it expires, 1 to 8760: 1 by default, 0 for never.
        :param invoicing: How the subscription it creates is invoiced.
        :param levels: The level of each usage-levels charge, by product code, as the usage it includes.
        :param metadata: The integrator's own key-value data, kept with the session and read back as sent.
        :param offer: What the subscription it creates is given beside its plan: its trial and grants. Left out, the plan's start offer, nothing when the customer already had it; `plan` or a catalog offer the customer already had is refused (`already_redeemed`).
        :param option: The option's alias; the first the currency sells when left out.
        :param plan: The plan, by code or id.
        :param quantities: The starting count of each managed quantity its seat charges count, by code.
        :param resource: A stored resource of the customer the subscription is for, `{"id": …}` or `{"type": …, "key": …}`; the whole customer when left out.
        :param start_date: When billing starts, today or later; the day it is paid when left out or passed by then.
        :param success_url: Absolute http(s) URL the customer is sent to once paid, `checkout_session_id` appended.
        :param trial: A trial in place of the chosen offer's: none, or one of its own terms. Left out, the chosen offer's.
        :param version: A published version's number; the active one when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/checkout-sessions",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCheckoutSession(
                        add_ons=add_ons,
                        billing_day_anchor=billing_day_anchor,
                        cancel_url=cancel_url,
                        charges=charges,
                        coupons=coupons,
                        currency=currency,
                        customer=customer,
                        end_date=end_date,
                        expires_in_hours=expires_in_hours,
                        invoicing=invoicing,
                        levels=levels,
                        metadata=metadata,
                        offer=offer,
                        option=option,
                        plan=plan,
                        quantities=quantities,
                        resource=resource,
                        start_date=start_date,
                        success_url=success_url,
                        trial=trial,
                        version=version,
                    ),
                    CreateCheckoutSession,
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
        return decode_response(response, CheckoutSession)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSession:
        """Get a checkout session

        With its hosted page while the customer can pay."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/checkout-sessions/{id}",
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
        return decode_response(response, CheckoutSession)

    async def cancel(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSession:
        """Cancel a checkout session

        Only while the customer has not paid (`created` or `awaiting_payment`); its page then
        refuses the payment.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/checkout-sessions/{id}/cancel",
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
        return decode_response(response, CheckoutSession)

    async def complete(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSession:
        """Complete a checkout on the test gateway

        Pays a checkout as its hosted page would, with a new test card that succeeds, for the amount
        the page shows: what the customer's payment does follows, its subscription created
        (`on_checkout`: activated), its plan changed or its add-ons bought. For tests and server-side
        integrations on a test instance: only a checkout whose customer pays by card on the test
        gateway is completed this way.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/checkout-sessions/{id}/complete",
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
        return decode_response(response, CheckoutSession)


class AsyncCheckoutSessionsWithRawResponse:
    """The methods of :class:`AsyncCheckoutSessions`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncCheckoutSessions) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.cancel = async_to_raw_response_wrapper(resource.cancel)
        self.complete = async_to_raw_response_wrapper(resource.complete)


class CheckoutSessions(ApiBaseSync):
    """Checkout sessions API."""

    @property
    def with_raw_response(self) -> CheckoutSessionsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return CheckoutSessionsWithRawResponse(self)

    def list(
        self,
        *,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        customer: str | None = None,
        subscription: str | None = None,
        status: builtins.list[CheckoutStatus] | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSessionsListPage:
        """List checkout sessions

        The tenant's plan checkouts, newest first unless `order=asc`, paged by cursor, without their
        page (`url`, read on a single one). Top-up checkouts are not listed.

        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first.
        :param customer: The customer's id, or its external id.
        :param subscription: Only the sessions of this subscription, by id or external id: the one an `on_checkout` subscription was created with, or one that created it.
        :param status: Only the sessions in one of these statuses: repeat the parameter for several (`?status=created&status=awaiting_payment`)."""

        def fetch(page_param: str | None) -> CheckoutSessionList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/checkout-sessions",
                    query_params=serialize_query_params(
                        {
                            "limit": limit,
                            "after": page_param,
                            "order": order,
                            "customer": customer,
                            "subscription": subscription,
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
            return decode_response(response, CheckoutSessionList)

        paging = CursorPaging[CheckoutSessionList, CheckoutSession](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return CheckoutSessionsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        customer: str,
        plan: str,
        add_ons: t.Sequence[AddOnPurchase | AddOnPurchaseParam] | None = None,
        billing_day_anchor: int | None | Unset = UNSET,
        cancel_url: str | None | Unset = UNSET,
        charges: CreateCharges | CreateChargesParam | None = None,
        coupons: builtins.list[str] | None = None,
        currency: str | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        expires_in_hours: int | None | Unset = UNSET,
        invoicing: InvoicingInput | InvoicingInputParam | None = None,
        levels: dict[str, Decimal] | None = None,
        metadata: dict[str, t.Any] | None | Unset = UNSET,
        offer: SubscriptionOfferInput
        | SubscriptionOfferInputParam
        | None
        | Unset = UNSET,
        option: str | None | Unset = UNSET,
        quantities: dict[str, Decimal] | None = None,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        start_date: date | None | Unset = UNSET,
        success_url: str | None | Unset = UNSET,
        trial: SubscriptionTrialInput
        | SubscriptionTrialInputParam
        | None
        | Unset = UNSET,
        version: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSession:
        """Create a checkout session

        A hosted checkout of a plan for a customer, checked as `POST /subscriptions` checks a
        subscription. The customer pays on `url`, which creates the subscription. Expires in an hour
        unless `expires_in_hours` says otherwise.

        :param add_ons: Add-ons bought with it, 100 at most.
        :param billing_day_anchor: The day of the month periods start on, 1 to 31; the start date's when left out.
        :param cancel_url: Absolute http(s) URL offered to the customer to leave without paying.
        :param charges: How its charges differ from its plan's: prices overridden, charges added or left out.
        :param coupons: Coupons, by id (`cou_…`) or code, 20 at most, each checked at `/coupons/*` and redeemed when it is paid.
        :param currency: What it is sold in (ISO 4217): its customer's, another refused (no need to send it). A customer without one buys in the one sent, required unless the plan bills nothing, and takes it on with the session.
        :param customer: The customer's id, or its external id.
        :param end_date: The day the subscription stops renewing; it renews until cancelled when left out.
        :param expires_in_hours: Hours before it expires, 1 to 8760: 1 by default, 0 for never.
        :param invoicing: How the subscription it creates is invoiced.
        :param levels: The level of each usage-levels charge, by product code, as the usage it includes.
        :param metadata: The integrator's own key-value data, kept with the session and read back as sent.
        :param offer: What the subscription it creates is given beside its plan: its trial and grants. Left out, the plan's start offer, nothing when the customer already had it; `plan` or a catalog offer the customer already had is refused (`already_redeemed`).
        :param option: The option's alias; the first the currency sells when left out.
        :param plan: The plan, by code or id.
        :param quantities: The starting count of each managed quantity its seat charges count, by code.
        :param resource: A stored resource of the customer the subscription is for, `{"id": …}` or `{"type": …, "key": …}`; the whole customer when left out.
        :param start_date: When billing starts, today or later; the day it is paid when left out or passed by then.
        :param success_url: Absolute http(s) URL the customer is sent to once paid, `checkout_session_id` appended.
        :param trial: A trial in place of the chosen offer's: none, or one of its own terms. Left out, the chosen offer's.
        :param version: A published version's number; the active one when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/checkout-sessions",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateCheckoutSession(
                        add_ons=add_ons,
                        billing_day_anchor=billing_day_anchor,
                        cancel_url=cancel_url,
                        charges=charges,
                        coupons=coupons,
                        currency=currency,
                        customer=customer,
                        end_date=end_date,
                        expires_in_hours=expires_in_hours,
                        invoicing=invoicing,
                        levels=levels,
                        metadata=metadata,
                        offer=offer,
                        option=option,
                        plan=plan,
                        quantities=quantities,
                        resource=resource,
                        start_date=start_date,
                        success_url=success_url,
                        trial=trial,
                        version=version,
                    ),
                    CreateCheckoutSession,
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
        return decode_response(response, CheckoutSession)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSession:
        """Get a checkout session

        With its hosted page while the customer can pay."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/checkout-sessions/{id}",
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
        return decode_response(response, CheckoutSession)

    def cancel(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSession:
        """Cancel a checkout session

        Only while the customer has not paid (`created` or `awaiting_payment`); its page then
        refuses the payment.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/checkout-sessions/{id}/cancel",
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
        return decode_response(response, CheckoutSession)

    def complete(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> CheckoutSession:
        """Complete a checkout on the test gateway

        Pays a checkout as its hosted page would, with a new test card that succeeds, for the amount
        the page shows: what the customer's payment does follows, its subscription created
        (`on_checkout`: activated), its plan changed or its add-ons bought. For tests and server-side
        integrations on a test instance: only a checkout whose customer pays by card on the test
        gateway is completed this way.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/checkout-sessions/{id}/complete",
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
        return decode_response(response, CheckoutSession)


class CheckoutSessionsWithRawResponse:
    """The methods of :class:`CheckoutSessions`, returning an :class:`APIResponse`."""

    def __init__(self, resource: CheckoutSessions) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.cancel = to_raw_response_wrapper(resource.cancel)
        self.complete = to_raw_response_wrapper(resource.complete)
