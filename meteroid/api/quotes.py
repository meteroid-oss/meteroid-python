# this file is @generated
"""Quotes API."""

from __future__ import annotations

import builtins
import typing as t
from datetime import date, datetime
from decimal import Decimal

from .. import models as _models
from ..models import (
    AcceptQuote,
    Activation,
    ActivationLiteral,
    CancelQuote,
    CreateCharges,
    CreatePhase,
    CreateQuote,
    CreateSubscriptionAddOn,
    CustomerActions,
    DuplicateQuote,
    Order,
    OrderLiteral,
    PaymentMethods,
    Quote,
    QuoteInvoicingInput,
    QuoteList,
    QuoteMinimumInput,
    QuoteSection,
    QuoteSigners,
    QuoteStatus,
    QuoteTerm,
    QuoteTrial,
    SendQuote,
    SentQuote,
    SubscriptionOfferInput,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncQuotesListPage,
    QuotesListPage,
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
        CreateChargesParam,
        CreatePhaseParam,
        CreateSubscriptionAddOnParam,
        CustomerActionsParam,
        PaymentMethodsParam,
        QuoteInvoicingInputParam,
        QuoteMinimumInputParam,
        QuoteSectionParam,
        QuoteSignersParam,
        QuoteTermParam,
        QuoteTrialParam,
        SubscriptionOfferInputParam,
    )


class AsyncQuotes(ApiBaseAsync):
    """Quotes API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncQuotesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncQuotesWithRawResponse(self)

    def list(
        self,
        *,
        customer: str | None = None,
        status: builtins.list[QuoteStatus] | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[Quote, AsyncQuotesListPage]:
        """List quotes

        The tenant's quotes, newest first unless `order=asc`, without what is read on a single one
        (charges, add-ons, coupons, minimum, schedule, term, signatures, totals).

        :param customer: Only this customer's: its id or its external id.
        :param status: Only those in one of these statuses: repeat the parameter for several (`?status=draft&status=pending`).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> QuoteList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/quotes",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "status": status,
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
            return decode_response(response, QuoteList)

        paging = CursorPaging[QuoteList, Quote](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(lambda: AsyncQuotesListPage._first(fetch, after, paging))

    async def create(
        self,
        *,
        customer: str,
        plan: str,
        activation: Activation | ActivationLiteral | str | None = None,
        add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
        | None = None,
        billing_day_anchor: int | None | Unset = UNSET,
        charges: CreateCharges | CreateChargesParam | None = None,
        coupons: builtins.list[str] | None = None,
        create_subscription_on_acceptance: bool | None = None,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        customer_actions: CustomerActions | CustomerActionsParam | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        hubspot_deal_id: str | None | Unset = UNSET,
        internal_notes: str | None | Unset = UNSET,
        invoicing: QuoteInvoicingInput | QuoteInvoicingInputParam | None = None,
        levels: dict[str, Decimal] | None = None,
        minimum: QuoteMinimumInput | QuoteMinimumInputParam | None | Unset = UNSET,
        number: str | None | Unset = UNSET,
        offer: SubscriptionOfferInput
        | SubscriptionOfferInputParam
        | None
        | Unset = UNSET,
        option: str | None | Unset = UNSET,
        overview: str | None | Unset = UNSET,
        payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET,
        phases: t.Sequence[CreatePhase | CreatePhaseParam] | None | Unset = UNSET,
        quantities: dict[str, Decimal] | None = None,
        sections: t.Sequence[QuoteSection | QuoteSectionParam] | None = None,
        signers: QuoteSigners | QuoteSignersParam | None = None,
        start_date: date | None | Unset = UNSET,
        term: QuoteTerm | QuoteTermParam | None | Unset = UNSET,
        terms: str | None | Unset = UNSET,
        trial: QuoteTrial | QuoteTrialParam | None | Unset = UNSET,
        version: int | None | Unset = UNSET,
        volume_agreement: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Create a quote

        A draft quote for the customer (its id or its external id) on a published version of a plan
        (by code or id), named as `POST /subscriptions` names a purchase: its option, seat counts,
        levels, price overrides, own charges, add-ons and coupons, and its price schedule (`phases`)
        and contract `term` (Enterprise). A quote is in its plan's currency; of a plan that bills
        nothing, in its customer's currency, else the tenant's.

        :param add_ons: Add-ons, each at its catalog price or its own (`override`), 100 at most.
        :param billing_day_anchor: 1 to 31.
        :param charges: How its charges differ from its plan's.
        :param coupons: Coupon codes, 20 at most.
        :param create_subscription_on_acceptance: Accepted, it converts into its subscription at once; true when left out. False: it is converted by `POST /quotes/{id}/convert`.
        :param currency: Checked when sent: a quote is in its plan's currency; of a plan that bills nothing, in its customer's currency, else the tenant's.
        :param custom_properties: Validated against the tenant's quote property definitions.
        :param customer: The customer's id or external id.
        :param expires_at: Past it, an unsigned quote expires.
        :param hubspot_deal_id: The HubSpot deal it is linked to, by id (advanced quoting).
        :param levels: The level of each usage-levels charge, by product code.
        :param minimum: Its own minimum in place of the plan's (Enterprise); the plan's when left out.
        :param number: Its number; the next of the tenant's when left out.
        :param offer: The offer it gives with its subscription: its plan's start offer when left out; `none` for none; a catalog offer by id.
        :param option: The option's alias; the first the plan's currency sells when left out.
        :param overview: Markdown before the pricing.
        :param payment_methods: How its subscription's invoices are paid, as `POST /subscriptions` takes it; as the invoicing entity offers when left out on create. A replace keeps the quote's when left out, and clears it on `null`.
        :param phases: Its price schedule (Enterprise), as a subscription's creation names it.
        :param plan: The plan, by code or id.
        :param quantities: The starting count of each managed quantity its seat charges count, by code.
        :param start_date: The day its subscription starts; the acceptance's when left out.
        :param term: Its contract term (Enterprise); a quote with a term has no end date. A lock-in or an early-termination fee (`cancellation`) is Enterprise's full contract terms.
        :param terms: Markdown after the pricing.
        :param version: A published version's number; the active one when left out.
        :param volume_agreement: The volume agreement its subscription joins on conversion, by id (Enterprise); none when left out or `null`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateQuote(
                        activation=activation,
                        add_ons=add_ons,
                        billing_day_anchor=billing_day_anchor,
                        charges=charges,
                        coupons=coupons,
                        create_subscription_on_acceptance=create_subscription_on_acceptance,
                        currency=currency,
                        custom_properties=custom_properties,
                        customer=customer,
                        customer_actions=customer_actions,
                        end_date=end_date,
                        expires_at=expires_at,
                        hubspot_deal_id=hubspot_deal_id,
                        internal_notes=internal_notes,
                        invoicing=invoicing,
                        levels=levels,
                        minimum=minimum,
                        number=number,
                        offer=offer,
                        option=option,
                        overview=overview,
                        payment_methods=payment_methods,
                        phases=phases,
                        plan=plan,
                        quantities=quantities,
                        sections=sections,
                        signers=signers,
                        start_date=start_date,
                        term=term,
                        terms=terms,
                        trial=trial,
                        version=version,
                        volume_agreement=volume_agreement,
                    ),
                    CreateQuote,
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
        return decode_response(response, Quote)

    async def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Get a quote

        Whole: its charges as plans render theirs, add-ons, coupons, minimum, price schedule and
        term, signers and signatures, totals, and the subscription it converted to or why its
        conversion failed."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/quotes/{id}",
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
        return decode_response(response, Quote)

    async def update(
        self,
        id: str,
        *,
        customer: str,
        plan: str,
        activation: Activation | ActivationLiteral | str | None = None,
        add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
        | None = None,
        billing_day_anchor: int | None | Unset = UNSET,
        charges: CreateCharges | CreateChargesParam | None = None,
        coupons: builtins.list[str] | None = None,
        create_subscription_on_acceptance: bool | None = None,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        customer_actions: CustomerActions | CustomerActionsParam | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        hubspot_deal_id: str | None | Unset = UNSET,
        internal_notes: str | None | Unset = UNSET,
        invoicing: QuoteInvoicingInput | QuoteInvoicingInputParam | None = None,
        levels: dict[str, Decimal] | None = None,
        minimum: QuoteMinimumInput | QuoteMinimumInputParam | None | Unset = UNSET,
        number: str | None | Unset = UNSET,
        offer: SubscriptionOfferInput
        | SubscriptionOfferInputParam
        | None
        | Unset = UNSET,
        option: str | None | Unset = UNSET,
        overview: str | None | Unset = UNSET,
        payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET,
        phases: t.Sequence[CreatePhase | CreatePhaseParam] | None | Unset = UNSET,
        quantities: dict[str, Decimal] | None = None,
        sections: t.Sequence[QuoteSection | QuoteSectionParam] | None = None,
        signers: QuoteSigners | QuoteSignersParam | None = None,
        start_date: date | None | Unset = UNSET,
        term: QuoteTerm | QuoteTermParam | None | Unset = UNSET,
        terms: str | None | Unset = UNSET,
        trial: QuoteTrial | QuoteTrialParam | None | Unset = UNSET,
        version: int | None | Unset = UNSET,
        volume_agreement: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Replace a quote

        A draft, or a pending quote nobody signed, written whole again as on create: what the body
        leaves out is cleared, but `payment_methods` (kept unless sent, `null` clears them). Its number
        is kept unless one is sent. What the API does not write is kept: the document's presentation
        set in the dashboard (template, cover, attachments, display options, consent text), the
        descriptions, order, discounts and usage examples of the charges still quoted, the charges
        whose product its conversion makes, the invoice threshold and the resource. A pending quote is
        checked as when it was sent (its payment schedule and volume agreement as sent), and with
        advanced quoting records a revision.

        :param add_ons: Add-ons, each at its catalog price or its own (`override`), 100 at most.
        :param billing_day_anchor: 1 to 31.
        :param charges: How its charges differ from its plan's.
        :param coupons: Coupon codes, 20 at most.
        :param create_subscription_on_acceptance: Accepted, it converts into its subscription at once; true when left out. False: it is converted by `POST /quotes/{id}/convert`.
        :param currency: Checked when sent: a quote is in its plan's currency; of a plan that bills nothing, in its customer's currency, else the tenant's.
        :param custom_properties: Validated against the tenant's quote property definitions.
        :param customer: The customer's id or external id.
        :param expires_at: Past it, an unsigned quote expires.
        :param hubspot_deal_id: The HubSpot deal it is linked to, by id (advanced quoting).
        :param levels: The level of each usage-levels charge, by product code.
        :param minimum: Its own minimum in place of the plan's (Enterprise); the plan's when left out.
        :param number: Its number; the next of the tenant's when left out.
        :param offer: The offer it gives with its subscription: its plan's start offer when left out; `none` for none; a catalog offer by id.
        :param option: The option's alias; the first the plan's currency sells when left out.
        :param overview: Markdown before the pricing.
        :param payment_methods: How its subscription's invoices are paid, as `POST /subscriptions` takes it; as the invoicing entity offers when left out on create. A replace keeps the quote's when left out, and clears it on `null`.
        :param phases: Its price schedule (Enterprise), as a subscription's creation names it.
        :param plan: The plan, by code or id.
        :param quantities: The starting count of each managed quantity its seat charges count, by code.
        :param start_date: The day its subscription starts; the acceptance's when left out.
        :param term: Its contract term (Enterprise); a quote with a term has no end date. A lock-in or an early-termination fee (`cancellation`) is Enterprise's full contract terms.
        :param terms: Markdown after the pricing.
        :param version: A published version's number; the active one when left out.
        :param volume_agreement: The volume agreement its subscription joins on conversion, by id (Enterprise); none when left out or `null`."""
        response = await self._request(
            ApiRequest(
                method="put",
                path="/api/v2/quotes/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    CreateQuote(
                        activation=activation,
                        add_ons=add_ons,
                        billing_day_anchor=billing_day_anchor,
                        charges=charges,
                        coupons=coupons,
                        create_subscription_on_acceptance=create_subscription_on_acceptance,
                        currency=currency,
                        custom_properties=custom_properties,
                        customer=customer,
                        customer_actions=customer_actions,
                        end_date=end_date,
                        expires_at=expires_at,
                        hubspot_deal_id=hubspot_deal_id,
                        internal_notes=internal_notes,
                        invoicing=invoicing,
                        levels=levels,
                        minimum=minimum,
                        number=number,
                        offer=offer,
                        option=option,
                        overview=overview,
                        payment_methods=payment_methods,
                        phases=phases,
                        plan=plan,
                        quantities=quantities,
                        sections=sections,
                        signers=signers,
                        start_date=start_date,
                        term=term,
                        terms=terms,
                        trial=trial,
                        version=version,
                        volume_agreement=volume_agreement,
                    ),
                    CreateQuote,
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
        return decode_response(response, Quote)

    async def accept(
        self,
        id: str,
        *,
        email: str,
        name: str,
        note: str | None | Unset = UNSET,
        title: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Accept a quote

        Records that a pending quote was accepted for the customer outside the portal (signed on
        paper, in another signing tool): a signature in the name of `name`, the signatures still
        missing (other recipients, countersigners) no longer awaited. Who recorded it is kept with the
        quote's evidence. A quote created with `create_subscription_on_acceptance` then converts on
        its own; another converts with `POST /api/v2/quotes/{id}/convert`.

        :param name: 1 to 255 characters.
        :param note: How and where it was accepted (the signed document's reference), kept with the signature; 4,096 characters at most.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/accept",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    AcceptQuote(
                        email=email,
                        name=name,
                        note=note,
                        title=title,
                    ),
                    AcceptQuote,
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
        return decode_response(response, Quote)

    async def cancel(
        self,
        id: str,
        *,
        reason: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Cancel a quote

        A draft or pending quote withdrawn: it can no longer be signed. The reason is sent with its
        `quote.cancelled` event.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/cancel",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CancelQuote(
                        reason=reason,
                    ),
                    CancelQuote,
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
        return decode_response(response, Quote)

    async def convert(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Convert a quote

        Creates the subscription an accepted quote sells, as it was accepted; the quote then names it
        in `subscription`. A quote converts once: one created with `create_subscription_on_acceptance`
        converts on its own on acceptance.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/convert",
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
        return decode_response(response, Quote)

    async def duplicate(
        self,
        id: str,
        *,
        customer: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Duplicate a quote

        A new draft selling what the quote sells, and how (its lines, schedule, term, signers and
        texts), without its number, signatures, sending or conversion; for another `customer` when
        one is named, its recipients then left out.

        :param customer: The new draft's customer (its id or its external id); the quote's when left out. Another customer's draft has no recipients.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/duplicate",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    DuplicateQuote(
                        customer=customer,
                    ),
                    DuplicateQuote,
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
        return decode_response(response, Quote)

    async def send(
        self,
        id: str,
        *,
        message: str | None | Unset = UNSET,
        recipient: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SentQuote:
        """Send a quote

        Publishes a draft (checked as it will convert, and approved when an approval rule asks it)
        and emails each recipient and manual countersigner their signing link, or only `recipient`.
        Answers the quote and the signing link of each signer emailed.

        :param message: Added to the email.
        :param recipient: One recipient's or countersigner's email.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/send",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    SendQuote(
                        message=message,
                        recipient=recipient,
                    ),
                    SendQuote,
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
        return decode_response(response, SentQuote)


class AsyncQuotesWithRawResponse:
    """The methods of :class:`AsyncQuotes`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncQuotes) -> None:
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.accept = async_to_raw_response_wrapper(resource.accept)
        self.cancel = async_to_raw_response_wrapper(resource.cancel)
        self.convert = async_to_raw_response_wrapper(resource.convert)
        self.duplicate = async_to_raw_response_wrapper(resource.duplicate)
        self.send = async_to_raw_response_wrapper(resource.send)


class Quotes(ApiBaseSync):
    """Quotes API."""

    @property
    def with_raw_response(self) -> QuotesWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return QuotesWithRawResponse(self)

    def list(
        self,
        *,
        customer: str | None = None,
        status: builtins.list[QuoteStatus] | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> QuotesListPage:
        """List quotes

        The tenant's quotes, newest first unless `order=asc`, without what is read on a single one
        (charges, add-ons, coupons, minimum, schedule, term, signatures, totals).

        :param customer: Only this customer's: its id or its external id.
        :param status: Only those in one of these statuses: repeat the parameter for several (`?status=draft&status=pending`).
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> QuoteList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/quotes",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "status": status,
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
            return decode_response(response, QuoteList)

        paging = CursorPaging[QuoteList, Quote](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return QuotesListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        customer: str,
        plan: str,
        activation: Activation | ActivationLiteral | str | None = None,
        add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
        | None = None,
        billing_day_anchor: int | None | Unset = UNSET,
        charges: CreateCharges | CreateChargesParam | None = None,
        coupons: builtins.list[str] | None = None,
        create_subscription_on_acceptance: bool | None = None,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        customer_actions: CustomerActions | CustomerActionsParam | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        hubspot_deal_id: str | None | Unset = UNSET,
        internal_notes: str | None | Unset = UNSET,
        invoicing: QuoteInvoicingInput | QuoteInvoicingInputParam | None = None,
        levels: dict[str, Decimal] | None = None,
        minimum: QuoteMinimumInput | QuoteMinimumInputParam | None | Unset = UNSET,
        number: str | None | Unset = UNSET,
        offer: SubscriptionOfferInput
        | SubscriptionOfferInputParam
        | None
        | Unset = UNSET,
        option: str | None | Unset = UNSET,
        overview: str | None | Unset = UNSET,
        payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET,
        phases: t.Sequence[CreatePhase | CreatePhaseParam] | None | Unset = UNSET,
        quantities: dict[str, Decimal] | None = None,
        sections: t.Sequence[QuoteSection | QuoteSectionParam] | None = None,
        signers: QuoteSigners | QuoteSignersParam | None = None,
        start_date: date | None | Unset = UNSET,
        term: QuoteTerm | QuoteTermParam | None | Unset = UNSET,
        terms: str | None | Unset = UNSET,
        trial: QuoteTrial | QuoteTrialParam | None | Unset = UNSET,
        version: int | None | Unset = UNSET,
        volume_agreement: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Create a quote

        A draft quote for the customer (its id or its external id) on a published version of a plan
        (by code or id), named as `POST /subscriptions` names a purchase: its option, seat counts,
        levels, price overrides, own charges, add-ons and coupons, and its price schedule (`phases`)
        and contract `term` (Enterprise). A quote is in its plan's currency; of a plan that bills
        nothing, in its customer's currency, else the tenant's.

        :param add_ons: Add-ons, each at its catalog price or its own (`override`), 100 at most.
        :param billing_day_anchor: 1 to 31.
        :param charges: How its charges differ from its plan's.
        :param coupons: Coupon codes, 20 at most.
        :param create_subscription_on_acceptance: Accepted, it converts into its subscription at once; true when left out. False: it is converted by `POST /quotes/{id}/convert`.
        :param currency: Checked when sent: a quote is in its plan's currency; of a plan that bills nothing, in its customer's currency, else the tenant's.
        :param custom_properties: Validated against the tenant's quote property definitions.
        :param customer: The customer's id or external id.
        :param expires_at: Past it, an unsigned quote expires.
        :param hubspot_deal_id: The HubSpot deal it is linked to, by id (advanced quoting).
        :param levels: The level of each usage-levels charge, by product code.
        :param minimum: Its own minimum in place of the plan's (Enterprise); the plan's when left out.
        :param number: Its number; the next of the tenant's when left out.
        :param offer: The offer it gives with its subscription: its plan's start offer when left out; `none` for none; a catalog offer by id.
        :param option: The option's alias; the first the plan's currency sells when left out.
        :param overview: Markdown before the pricing.
        :param payment_methods: How its subscription's invoices are paid, as `POST /subscriptions` takes it; as the invoicing entity offers when left out on create. A replace keeps the quote's when left out, and clears it on `null`.
        :param phases: Its price schedule (Enterprise), as a subscription's creation names it.
        :param plan: The plan, by code or id.
        :param quantities: The starting count of each managed quantity its seat charges count, by code.
        :param start_date: The day its subscription starts; the acceptance's when left out.
        :param term: Its contract term (Enterprise); a quote with a term has no end date. A lock-in or an early-termination fee (`cancellation`) is Enterprise's full contract terms.
        :param terms: Markdown after the pricing.
        :param version: A published version's number; the active one when left out.
        :param volume_agreement: The volume agreement its subscription joins on conversion, by id (Enterprise); none when left out or `null`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateQuote(
                        activation=activation,
                        add_ons=add_ons,
                        billing_day_anchor=billing_day_anchor,
                        charges=charges,
                        coupons=coupons,
                        create_subscription_on_acceptance=create_subscription_on_acceptance,
                        currency=currency,
                        custom_properties=custom_properties,
                        customer=customer,
                        customer_actions=customer_actions,
                        end_date=end_date,
                        expires_at=expires_at,
                        hubspot_deal_id=hubspot_deal_id,
                        internal_notes=internal_notes,
                        invoicing=invoicing,
                        levels=levels,
                        minimum=minimum,
                        number=number,
                        offer=offer,
                        option=option,
                        overview=overview,
                        payment_methods=payment_methods,
                        phases=phases,
                        plan=plan,
                        quantities=quantities,
                        sections=sections,
                        signers=signers,
                        start_date=start_date,
                        term=term,
                        terms=terms,
                        trial=trial,
                        version=version,
                        volume_agreement=volume_agreement,
                    ),
                    CreateQuote,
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
        return decode_response(response, Quote)

    def retrieve(
        self,
        id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Get a quote

        Whole: its charges as plans render theirs, add-ons, coupons, minimum, price schedule and
        term, signers and signatures, totals, and the subscription it converted to or why its
        conversion failed."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/quotes/{id}",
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
        return decode_response(response, Quote)

    def update(
        self,
        id: str,
        *,
        customer: str,
        plan: str,
        activation: Activation | ActivationLiteral | str | None = None,
        add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
        | None = None,
        billing_day_anchor: int | None | Unset = UNSET,
        charges: CreateCharges | CreateChargesParam | None = None,
        coupons: builtins.list[str] | None = None,
        create_subscription_on_acceptance: bool | None = None,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        customer_actions: CustomerActions | CustomerActionsParam | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        expires_at: datetime | None | Unset = UNSET,
        hubspot_deal_id: str | None | Unset = UNSET,
        internal_notes: str | None | Unset = UNSET,
        invoicing: QuoteInvoicingInput | QuoteInvoicingInputParam | None = None,
        levels: dict[str, Decimal] | None = None,
        minimum: QuoteMinimumInput | QuoteMinimumInputParam | None | Unset = UNSET,
        number: str | None | Unset = UNSET,
        offer: SubscriptionOfferInput
        | SubscriptionOfferInputParam
        | None
        | Unset = UNSET,
        option: str | None | Unset = UNSET,
        overview: str | None | Unset = UNSET,
        payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET,
        phases: t.Sequence[CreatePhase | CreatePhaseParam] | None | Unset = UNSET,
        quantities: dict[str, Decimal] | None = None,
        sections: t.Sequence[QuoteSection | QuoteSectionParam] | None = None,
        signers: QuoteSigners | QuoteSignersParam | None = None,
        start_date: date | None | Unset = UNSET,
        term: QuoteTerm | QuoteTermParam | None | Unset = UNSET,
        terms: str | None | Unset = UNSET,
        trial: QuoteTrial | QuoteTrialParam | None | Unset = UNSET,
        version: int | None | Unset = UNSET,
        volume_agreement: str | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Replace a quote

        A draft, or a pending quote nobody signed, written whole again as on create: what the body
        leaves out is cleared, but `payment_methods` (kept unless sent, `null` clears them). Its number
        is kept unless one is sent. What the API does not write is kept: the document's presentation
        set in the dashboard (template, cover, attachments, display options, consent text), the
        descriptions, order, discounts and usage examples of the charges still quoted, the charges
        whose product its conversion makes, the invoice threshold and the resource. A pending quote is
        checked as when it was sent (its payment schedule and volume agreement as sent), and with
        advanced quoting records a revision.

        :param add_ons: Add-ons, each at its catalog price or its own (`override`), 100 at most.
        :param billing_day_anchor: 1 to 31.
        :param charges: How its charges differ from its plan's.
        :param coupons: Coupon codes, 20 at most.
        :param create_subscription_on_acceptance: Accepted, it converts into its subscription at once; true when left out. False: it is converted by `POST /quotes/{id}/convert`.
        :param currency: Checked when sent: a quote is in its plan's currency; of a plan that bills nothing, in its customer's currency, else the tenant's.
        :param custom_properties: Validated against the tenant's quote property definitions.
        :param customer: The customer's id or external id.
        :param expires_at: Past it, an unsigned quote expires.
        :param hubspot_deal_id: The HubSpot deal it is linked to, by id (advanced quoting).
        :param levels: The level of each usage-levels charge, by product code.
        :param minimum: Its own minimum in place of the plan's (Enterprise); the plan's when left out.
        :param number: Its number; the next of the tenant's when left out.
        :param offer: The offer it gives with its subscription: its plan's start offer when left out; `none` for none; a catalog offer by id.
        :param option: The option's alias; the first the plan's currency sells when left out.
        :param overview: Markdown before the pricing.
        :param payment_methods: How its subscription's invoices are paid, as `POST /subscriptions` takes it; as the invoicing entity offers when left out on create. A replace keeps the quote's when left out, and clears it on `null`.
        :param phases: Its price schedule (Enterprise), as a subscription's creation names it.
        :param plan: The plan, by code or id.
        :param quantities: The starting count of each managed quantity its seat charges count, by code.
        :param start_date: The day its subscription starts; the acceptance's when left out.
        :param term: Its contract term (Enterprise); a quote with a term has no end date. A lock-in or an early-termination fee (`cancellation`) is Enterprise's full contract terms.
        :param terms: Markdown after the pricing.
        :param version: A published version's number; the active one when left out.
        :param volume_agreement: The volume agreement its subscription joins on conversion, by id (Enterprise); none when left out or `null`."""
        response = self._request(
            ApiRequest(
                method="put",
                path="/api/v2/quotes/{id}",
                path_params={
                    "id": id,
                },
                json_body=to_json_value(
                    CreateQuote(
                        activation=activation,
                        add_ons=add_ons,
                        billing_day_anchor=billing_day_anchor,
                        charges=charges,
                        coupons=coupons,
                        create_subscription_on_acceptance=create_subscription_on_acceptance,
                        currency=currency,
                        custom_properties=custom_properties,
                        customer=customer,
                        customer_actions=customer_actions,
                        end_date=end_date,
                        expires_at=expires_at,
                        hubspot_deal_id=hubspot_deal_id,
                        internal_notes=internal_notes,
                        invoicing=invoicing,
                        levels=levels,
                        minimum=minimum,
                        number=number,
                        offer=offer,
                        option=option,
                        overview=overview,
                        payment_methods=payment_methods,
                        phases=phases,
                        plan=plan,
                        quantities=quantities,
                        sections=sections,
                        signers=signers,
                        start_date=start_date,
                        term=term,
                        terms=terms,
                        trial=trial,
                        version=version,
                        volume_agreement=volume_agreement,
                    ),
                    CreateQuote,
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
        return decode_response(response, Quote)

    def accept(
        self,
        id: str,
        *,
        email: str,
        name: str,
        note: str | None | Unset = UNSET,
        title: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Accept a quote

        Records that a pending quote was accepted for the customer outside the portal (signed on
        paper, in another signing tool): a signature in the name of `name`, the signatures still
        missing (other recipients, countersigners) no longer awaited. Who recorded it is kept with the
        quote's evidence. A quote created with `create_subscription_on_acceptance` then converts on
        its own; another converts with `POST /api/v2/quotes/{id}/convert`.

        :param name: 1 to 255 characters.
        :param note: How and where it was accepted (the signed document's reference), kept with the signature; 4,096 characters at most.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/accept",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    AcceptQuote(
                        email=email,
                        name=name,
                        note=note,
                        title=title,
                    ),
                    AcceptQuote,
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
        return decode_response(response, Quote)

    def cancel(
        self,
        id: str,
        *,
        reason: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Cancel a quote

        A draft or pending quote withdrawn: it can no longer be signed. The reason is sent with its
        `quote.cancelled` event.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/cancel",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CancelQuote(
                        reason=reason,
                    ),
                    CancelQuote,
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
        return decode_response(response, Quote)

    def convert(
        self,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Convert a quote

        Creates the subscription an accepted quote sells, as it was accepted; the quote then names it
        in `subscription`. A quote converts once: one created with `create_subscription_on_acceptance`
        converts on its own on acceptance.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/convert",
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
        return decode_response(response, Quote)

    def duplicate(
        self,
        id: str,
        *,
        customer: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Quote:
        """Duplicate a quote

        A new draft selling what the quote sells, and how (its lines, schedule, term, signers and
        texts), without its number, signatures, sending or conversion; for another `customer` when
        one is named, its recipients then left out.

        :param customer: The new draft's customer (its id or its external id); the quote's when left out. Another customer's draft has no recipients.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/duplicate",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    DuplicateQuote(
                        customer=customer,
                    ),
                    DuplicateQuote,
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
        return decode_response(response, Quote)

    def send(
        self,
        id: str,
        *,
        message: str | None | Unset = UNSET,
        recipient: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SentQuote:
        """Send a quote

        Publishes a draft (checked as it will convert, and approved when an approval rule asks it)
        and emails each recipient and manual countersigner their signing link, or only `recipient`.
        Answers the quote and the signing link of each signer emailed.

        :param message: Added to the email.
        :param recipient: One recipient's or countersigner's email.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/quotes/{id}/send",
                path_params={
                    "id": id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    SendQuote(
                        message=message,
                        recipient=recipient,
                    ),
                    SendQuote,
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
        return decode_response(response, SentQuote)


class QuotesWithRawResponse:
    """The methods of :class:`Quotes`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Quotes) -> None:
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.accept = to_raw_response_wrapper(resource.accept)
        self.cancel = to_raw_response_wrapper(resource.cancel)
        self.convert = to_raw_response_wrapper(resource.convert)
        self.duplicate = to_raw_response_wrapper(resource.duplicate)
        self.send = to_raw_response_wrapper(resource.send)
