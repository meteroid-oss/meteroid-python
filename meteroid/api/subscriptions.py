# this file is @generated
"""Subscriptions API."""

from __future__ import annotations

import builtins
import functools
import typing as t
from datetime import date, datetime
from decimal import Decimal

from .. import models as _models
from ..models import (
    Activation,
    ActivationLiteral,
    ApplyOffer,
    CancelSubscription,
    ChangePreview,
    ChangeResult,
    CreateCharges,
    CreatePhase,
    CreateSubscription,
    CreateSubscriptionAddOn,
    EndTermEarly,
    EntitlementInput,
    InvoicingInput,
    InvoicingPatch,
    Order,
    OrderLiteral,
    PaymentMethods,
    QuoteTerm,
    ResourceName,
    Subscription,
    SubscriptionList,
    SubscriptionMinimumInput,
    SubscriptionOfferInput,
    SubscriptionPortalInput,
    SubscriptionStatus,
    SubscriptionSummary,
    SubscriptionTrialInput,
    TrialListParam,
    TrialListParamLiteral,
    UpcomingInvoice,
    UpdateSubscription,
    When,
)
from ..serialization import UNSET, Unset, to_json_value
from ._pages import (
    AsyncSubscriptionsListPage,
    SubscriptionsListPage,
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
from .subscriptions_amendments import (
    AsyncSubscriptionsAmendments,
    AsyncSubscriptionsAmendmentsWithRawResponse,
    SubscriptionsAmendments,
    SubscriptionsAmendmentsWithRawResponse,
)
from .subscriptions_coupons import (
    AsyncSubscriptionsCoupons,
    AsyncSubscriptionsCouponsWithRawResponse,
    SubscriptionsCoupons,
    SubscriptionsCouponsWithRawResponse,
)
from .subscriptions_levels import (
    AsyncSubscriptionsLevels,
    AsyncSubscriptionsLevelsWithRawResponse,
    SubscriptionsLevels,
    SubscriptionsLevelsWithRawResponse,
)
from .subscriptions_phases import (
    AsyncSubscriptionsPhases,
    AsyncSubscriptionsPhasesWithRawResponse,
    SubscriptionsPhases,
    SubscriptionsPhasesWithRawResponse,
)
from .subscriptions_plan_change import (
    AsyncSubscriptionsPlanChange,
    AsyncSubscriptionsPlanChangeWithRawResponse,
    SubscriptionsPlanChange,
    SubscriptionsPlanChangeWithRawResponse,
)
from .subscriptions_quantities import (
    AsyncSubscriptionsQuantities,
    AsyncSubscriptionsQuantitiesWithRawResponse,
    SubscriptionsQuantities,
    SubscriptionsQuantitiesWithRawResponse,
)
from .subscriptions_schedule import (
    AsyncSubscriptionsSchedule,
    AsyncSubscriptionsScheduleWithRawResponse,
    SubscriptionsSchedule,
    SubscriptionsScheduleWithRawResponse,
)
from .subscriptions_trial import (
    AsyncSubscriptionsTrial,
    AsyncSubscriptionsTrialWithRawResponse,
    SubscriptionsTrial,
    SubscriptionsTrialWithRawResponse,
)

if t.TYPE_CHECKING:
    from ..models import (
        CreateChargesParam,
        CreatePhaseParam,
        CreateSubscriptionAddOnParam,
        EndTermEarlyParam,
        EntitlementInputParam,
        InvoicingInputParam,
        InvoicingPatchParam,
        PaymentMethodsParam,
        QuoteTermParam,
        ResourceNameParam,
        SubscriptionMinimumInputParam,
        SubscriptionOfferInputParam,
        SubscriptionPortalInputParam,
        SubscriptionTrialInputParam,
        WhenParam,
    )


class AsyncSubscriptions(ApiBaseAsync):
    """Subscriptions API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsWithRawResponse(self)

    @functools.cached_property
    def amendments(self) -> AsyncSubscriptionsAmendments:
        """The amendments API."""
        return AsyncSubscriptionsAmendments(self._cfg, self._httpx_client)

    @functools.cached_property
    def coupons(self) -> AsyncSubscriptionsCoupons:
        """The coupons API."""
        return AsyncSubscriptionsCoupons(self._cfg, self._httpx_client)

    @functools.cached_property
    def levels(self) -> AsyncSubscriptionsLevels:
        """The levels API."""
        return AsyncSubscriptionsLevels(self._cfg, self._httpx_client)

    @functools.cached_property
    def phases(self) -> AsyncSubscriptionsPhases:
        """The phases API."""
        return AsyncSubscriptionsPhases(self._cfg, self._httpx_client)

    @functools.cached_property
    def plan_change(self) -> AsyncSubscriptionsPlanChange:
        """The plan change API."""
        return AsyncSubscriptionsPlanChange(self._cfg, self._httpx_client)

    @functools.cached_property
    def quantities(self) -> AsyncSubscriptionsQuantities:
        """The quantities API."""
        return AsyncSubscriptionsQuantities(self._cfg, self._httpx_client)

    @functools.cached_property
    def schedule(self) -> AsyncSubscriptionsSchedule:
        """The schedule API."""
        return AsyncSubscriptionsSchedule(self._cfg, self._httpx_client)

    @functools.cached_property
    def trial(self) -> AsyncSubscriptionsTrial:
        """The trial API."""
        return AsyncSubscriptionsTrial(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        customer: str | None = None,
        plan: str | None = None,
        status: builtins.list[SubscriptionStatus] | None = None,
        updated_after: datetime | None = None,
        created_after: datetime | None = None,
        created_before: datetime | None = None,
        trial: TrialListParam | TrialListParamLiteral | None = None,
        trial_ends_within_days: int | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> AsyncPaginator[SubscriptionSummary, AsyncSubscriptionsListPage]:
        """List subscriptions

        The tenant's subscriptions, newest first unless `order=asc`, paged by cursor, without what is
        read on a single one (charges, quantities, add-ons, coupons, schedule).

        :param customer: Only this customer's: its id or external id.
        :param plan: Only those on this plan, by code or id.
        :param status: Only those in one of these statuses: repeat the parameter for several (`?status=active&status=trial_active`).
        :param updated_after: Only those changed after this moment (RFC 3339), to sync changes since a last read. A change can commit under a time earlier than one already read: ask from the latest `updated_at` read minus 5 minutes, and skip what reads again unchanged.
        :param created_after: Only those created after this moment (RFC 3339).
        :param created_before: Only those created before this moment (RFC 3339).
        :param trial: Only those whose trial is ending (running, ending within `trial_ends_within_days`), awaiting a decision or awaiting payment.
        :param trial_ends_within_days: With `trial=ending`: within this many days from today, 1 to 3650; 7 by default.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        async def fetch(page_param: str | None) -> SubscriptionList:
            response = await self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/subscriptions",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "plan": plan,
                            "status": status,
                            "updated_after": updated_after,
                            "created_after": created_after,
                            "created_before": created_before,
                            "trial": trial,
                            "trial_ends_within_days": trial_ends_within_days,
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
            return decode_response(response, SubscriptionList)

        paging = CursorPaging[SubscriptionList, SubscriptionSummary](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return AsyncPaginator(
            lambda: AsyncSubscriptionsListPage._first(fetch, after, paging)
        )

    async def create(
        self,
        *,
        customer: str,
        plan: str,
        idempotency_key: str,
        activation: Activation | ActivationLiteral | str | None = None,
        add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
        | None = None,
        billing_day_anchor: int | None | Unset = UNSET,
        charges: CreateCharges | CreateChargesParam | None = None,
        coupons: builtins.list[str] | None = None,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        entitlement_overrides: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None = None,
        external_id: str | None | Unset = UNSET,
        invoicing: InvoicingInput | InvoicingInputParam | None = None,
        levels: dict[str, Decimal] | None = None,
        minimum: SubscriptionMinimumInput
        | SubscriptionMinimumInputParam
        | None
        | Unset = UNSET,
        offer: SubscriptionOfferInput
        | SubscriptionOfferInputParam
        | None
        | Unset = UNSET,
        option: str | None | Unset = UNSET,
        payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET,
        phases: t.Sequence[CreatePhase | CreatePhaseParam] | None | Unset = UNSET,
        portal: SubscriptionPortalInput
        | SubscriptionPortalInputParam
        | None
        | Unset = UNSET,
        quantities: dict[str, Decimal] | None = None,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        skip_past_invoices: bool | None = None,
        start_date: date | None | Unset = UNSET,
        term: QuoteTerm | QuoteTermParam | None | Unset = UNSET,
        trial: SubscriptionTrialInput
        | SubscriptionTrialInputParam
        | None
        | Unset = UNSET,
        version: int | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Create a subscription

        Puts a customer on a plan. It is sold in the customer's currency when the plan sells it, else
        in the plan's; a `currency` sent must match. A refused offer or coupon answers its code
        (`already_redeemed`, `not_redeemable`, `not_eligible`, `not_applicable`…) at `/offer` or
        `/coupons/*`. A retry with the same `Idempotency-Key` never creates a second subscription.

        :param activation: What starts it; `on_start` when left out.
        :param add_ons: Add-ons bought with it, 100 at most.
        :param billing_day_anchor: The day of the month periods start on, 1 to 31; the start date's when left out.
        :param charges: How its charges differ from its plan's: prices overridden, charges added or left out.
        :param coupons: Coupons, by id (`cou_…`) or code, 20 at most, each checked as a creation redeems it (a refusal at `/coupons/*`).
        :param currency: What it is sold in (ISO 4217): its customer's, another refused (no need to send it). A customer without one buys in the one sent, required unless the plan bills nothing, and adopts it once billed.
        :param custom_properties: Validated against the tenant's custom property definitions.
        :param customer: The customer's id, or its external id.
        :param end_date: The day it stops renewing and completes; it renews until cancelled when left out.
        :param entitlement_overrides: The subscription's own entitlement rows, above its plan's (`set` only).
        :param external_id: The integrator's own id, unique per tenant, 1 to 255 bytes; paths take it in place of the id. One taken answers `409 code_taken`.
        :param invoicing: How it is invoiced.
        :param levels: The level of each usage-levels charge, by product code, as the usage it includes: `{"api": "10000"}`. The lowest when left out.
        :param minimum: Its minimum: the plan's when left out, none, or its own (Enterprise).
        :param offer: What it is given beside its plan: its trial and grants. Left out, the plan's start offer, nothing when the customer already had it; `plan` or a catalog offer the customer already had is refused (`already_redeemed` at `/offer`).
        :param option: The option's alias; the first the currency sells when left out.
        :param payment_methods: How its invoices are paid; as its invoicing entity offers when left out.
        :param phases: Its phases, in place of its plan version's: the plan's when left out, none when empty. Phases of its own are Enterprise.
        :param plan: The plan, by code or id.
        :param portal: How the customer portal treats it (a plan feature): a portal policy in place of its plan's default, and actions set over the policy. Left out, it follows its plan's default.
        :param quantities: The starting count of each managed quantity its seat charges count, by code: `{"users": "12"}`.
        :param resource: A stored resource of the customer to subscribe for, `{"id": …}` or `{"type": …, "key": …}`; the whole customer when left out.
        :param skip_past_invoices: With a past `start_date`: no invoice for the periods before the current one, which it starts in (a subscription moved from another system). False when left out.
        :param start_date: The day it starts; today when left out. A past date bills the periods since, unless `skip_past_invoices`.
        :param term: Its contract term, in place of its plan version's default (Enterprise): the plan's when left out, none when `null`.
        :param trial: A trial in place of the chosen offer's: none, or one of its own terms. Left out (or `null`), the chosen offer's.
        :param version: A published version's number; the active one when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateSubscription(
                        activation=activation,
                        add_ons=add_ons,
                        billing_day_anchor=billing_day_anchor,
                        charges=charges,
                        coupons=coupons,
                        currency=currency,
                        custom_properties=custom_properties,
                        customer=customer,
                        end_date=end_date,
                        entitlement_overrides=entitlement_overrides,
                        external_id=external_id,
                        invoicing=invoicing,
                        levels=levels,
                        minimum=minimum,
                        offer=offer,
                        option=option,
                        payment_methods=payment_methods,
                        phases=phases,
                        plan=plan,
                        portal=portal,
                        quantities=quantities,
                        resource=resource,
                        skip_past_invoices=skip_past_invoices,
                        start_date=start_date,
                        term=term,
                        trial=trial,
                        version=version,
                    ),
                    CreateSubscription,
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
        return decode_response(response, Subscription)

    async def retrieve(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Get a subscription

        By id, or by the external id it was created with."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, Subscription)

    async def update(
        self,
        id_or_external_id: str,
        *,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        entitlement_overrides: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        external_id: str | None | Unset = UNSET,
        invoicing: InvoicingPatch | InvoicingPatchParam | None | Unset = UNSET,
        payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Update a subscription

        A JSON merge patch: a field left out is unchanged, `null` clears it. `custom_properties`
        merge; `entitlement_overrides` is replaced whole; the resource changes only before
        activation. An end date inside a billed period is a cancellation on that date. A refused
        patch changes nothing. Change the plan, charges and seats through the change endpoints.

        :param custom_properties: Merged into the subscription's, validated against the tenant's custom property definitions.
        :param end_date: The day it stops renewing and completes; `null`: it renews until cancelled. Only what is not billed yet moves: a date after today that cuts no period already billed (a date inside one is a cancellation on that date: `POST …/cancel`). Refused while a cancellation is scheduled, or a change on or after the date.
        :param entitlement_overrides: The subscription's own entitlement rows, written whole (`set` only): a row read back the same keeps its id and history, one changed gets a successor, one left out is revoked. `[]` revokes them all.
        :param external_id: The integrator's own id, unique per tenant; `null` clears it.
        :param invoicing: Its invoicing terms from now on, merged field by field.
        :param payment_methods: How its invoices are paid from now on, replaced whole; `null`: as its invoicing entity offers.
        :param resource: A stored resource of the customer to subscribe for, `{"id": …}` or `{"type": …, "key": …}`; `null`: the whole customer. Only before the subscription is active."""
        response = await self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/subscriptions/{id_or_external_id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    UpdateSubscription(
                        custom_properties=custom_properties,
                        end_date=end_date,
                        entitlement_overrides=entitlement_overrides,
                        external_id=external_id,
                        invoicing=invoicing,
                        payment_methods=payment_methods,
                        resource=resource,
                    ),
                    UpdateSubscription,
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
        return decode_response(response, Subscription)

    async def activate(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Activate a subscription

        Starts a subscription created with `activation: manual`, as its start date would have: it
        opens its first period and bills it, unless a free trial defers billing to the trial's end.
        The change result names the invoice issued, if any. An `Idempotency-Key` is required.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/activate",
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
        return decode_response(response, ChangeResult)

    async def cancel(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str,
        end_term_early: EndTermEarly | EndTermEarlyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Cancel a subscription

        `immediate` (the period settles through now), at `period_end`, or on a `date` (today or
        later, not after the subscription's end). An immediate cancellation answers the final invoice
        and its credit note. A new cancellation replaces a scheduled one; `POST …/cancel/revoke`
        revokes it. An ended subscription is refused (`409`). Dated before the day its contract term
        lets it end, a lock-in refuses it (`409`) unless `end_term_early` gives the reason; a term
        with an early-termination fee bills it on the final invoice and keeps the period billed in
        advance.

        :param end_term_early: Ends the contract term early: a cancellation dated before the first day its term lets the subscription end, which a lock-in (`at_term_end`) refuses without it (`409`). Recorded with its reason on the subscription's activity. Refused when the term lets the subscription end then (`422`).
        :param reason: Why it is cancelled, kept with the cancellation; blank reads as none (`end_term_early`'s reason then).
        :param when: Required: `immediate`, `period_end` or `date` (today or later, not after the subscription's own end).
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/cancel",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CancelSubscription(
                        end_term_early=end_term_early,
                        reason=reason,
                        when=when,
                    ),
                    CancelSubscription,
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
        return decode_response(response, ChangeResult)

    async def preview_cancellation(
        self,
        id_or_external_id: str,
        *,
        end_term_early: EndTermEarly | EndTermEarlyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview a cancellation

        When the cancellation would take effect, and what it would issue: the invoice settling the
        period it ends (what was consumed until then) and the credit note giving back the time billed
        in advance after it, each as the facts with the ending laid over them price it. One that
        cannot be priced is left out and named in `missing` (`incomplete: true`). A cancellation
        ending its contract term early reads what that bills (`early_termination`), its fee and the
        milestones it bills on the final invoice; with `end_term_early`, as the operator ends it.

        :param end_term_early: Ends the contract term early: a cancellation dated before the first day its term lets the subscription end, which a lock-in (`at_term_end`) refuses without it (`409`). Recorded with its reason on the subscription's activity. Refused when the term lets the subscription end then (`422`).
        :param reason: Why it is cancelled, kept with the cancellation; blank reads as none (`end_term_early`'s reason then).
        :param when: Required: `immediate`, `period_end` or `date` (today or later, not after the subscription's own end)."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/cancel/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    CancelSubscription(
                        end_term_early=end_term_early,
                        reason=reason,
                        when=when,
                    ),
                    CancelSubscription,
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
        return decode_response(response, ChangePreview)

    async def revoke_cancellation(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Revoke a cancellation

        Withdraws the cancellation waiting for its date: the subscription renews again. The same as
        `DELETE …/schedule/{id}` with the cancellation's id, without reading the schedule first.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/cancel/revoke",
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
        return decode_response(response, Subscription)

    async def end_grant(
        self,
        id_or_external_id: str,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """End a subscription's grant

        Ends one grant of the subscription's offer now:
        - a discount stops applying to invoices finalized from now; issued ones keep it;
        - credit ends, the rest lapsing as at expiry;
        - an entitlement or a dated add-on's free window ends today.

        Sends `offer.grant_ended` once, reason `revoked`. On a subscription not started, a grant that
        applied nothing yet is refused (`not_applicable`): cancel the subscription instead.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/grants/{id}/end",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, Subscription)

    async def apply_offer(
        self,
        id_or_external_id: str,
        *,
        offer: str,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Apply an offer to a subscription

        Plan feature.

        Gives a running subscription (active or in its trial, no cancellation or plan change pending)
        a catalog offer's grants now: from today, its discounts from the next period, the period in
        course billed as it is. Refused for an offer with a trial, one the subscription has, one the
        customer was already given, or discounts that would start after the subscription's end.

        :param offer: The catalog offer, by code or id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/offers",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ApplyOffer(
                        offer=offer,
                    ),
                    ApplyOffer,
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
        return decode_response(response, Subscription)

    async def retrieve_upcoming_invoice(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UpcomingInvoice:
        """Get a subscription's upcoming invoice

        The next invoice as it would be issued today; nothing is written. It holds the next period's
        fixed charges, this period's usage so far, discounts, tax and any scheduled change. Applied
        credit is an estimate. For where usage is heading, read the subscription's usage
        (`projected_costs`). Counts towards the usage reads' rate limit."""
        response = await self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/upcoming-invoice",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, UpcomingInvoice)


class AsyncSubscriptionsWithRawResponse:
    """The methods of :class:`AsyncSubscriptions`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptions) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource.list)
        self.create = async_to_raw_response_wrapper(resource.create)
        self.retrieve = async_to_raw_response_wrapper(resource.retrieve)
        self.update = async_to_raw_response_wrapper(resource.update)
        self.activate = async_to_raw_response_wrapper(resource.activate)
        self.cancel = async_to_raw_response_wrapper(resource.cancel)
        self.preview_cancellation = async_to_raw_response_wrapper(
            resource.preview_cancellation
        )
        self.revoke_cancellation = async_to_raw_response_wrapper(
            resource.revoke_cancellation
        )
        self.end_grant = async_to_raw_response_wrapper(resource.end_grant)
        self.apply_offer = async_to_raw_response_wrapper(resource.apply_offer)
        self.retrieve_upcoming_invoice = async_to_raw_response_wrapper(
            resource.retrieve_upcoming_invoice
        )

    @property
    def amendments(self) -> AsyncSubscriptionsAmendmentsWithRawResponse:
        """The amendments API."""
        return AsyncSubscriptionsAmendmentsWithRawResponse(self._resource.amendments)

    @property
    def coupons(self) -> AsyncSubscriptionsCouponsWithRawResponse:
        """The coupons API."""
        return AsyncSubscriptionsCouponsWithRawResponse(self._resource.coupons)

    @property
    def levels(self) -> AsyncSubscriptionsLevelsWithRawResponse:
        """The levels API."""
        return AsyncSubscriptionsLevelsWithRawResponse(self._resource.levels)

    @property
    def phases(self) -> AsyncSubscriptionsPhasesWithRawResponse:
        """The phases API."""
        return AsyncSubscriptionsPhasesWithRawResponse(self._resource.phases)

    @property
    def plan_change(self) -> AsyncSubscriptionsPlanChangeWithRawResponse:
        """The plan change API."""
        return AsyncSubscriptionsPlanChangeWithRawResponse(self._resource.plan_change)

    @property
    def quantities(self) -> AsyncSubscriptionsQuantitiesWithRawResponse:
        """The quantities API."""
        return AsyncSubscriptionsQuantitiesWithRawResponse(self._resource.quantities)

    @property
    def schedule(self) -> AsyncSubscriptionsScheduleWithRawResponse:
        """The schedule API."""
        return AsyncSubscriptionsScheduleWithRawResponse(self._resource.schedule)

    @property
    def trial(self) -> AsyncSubscriptionsTrialWithRawResponse:
        """The trial API."""
        return AsyncSubscriptionsTrialWithRawResponse(self._resource.trial)


class Subscriptions(ApiBaseSync):
    """Subscriptions API."""

    @property
    def with_raw_response(self) -> SubscriptionsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsWithRawResponse(self)

    @functools.cached_property
    def amendments(self) -> SubscriptionsAmendments:
        """The amendments API."""
        return SubscriptionsAmendments(self._cfg, self._httpx_client)

    @functools.cached_property
    def coupons(self) -> SubscriptionsCoupons:
        """The coupons API."""
        return SubscriptionsCoupons(self._cfg, self._httpx_client)

    @functools.cached_property
    def levels(self) -> SubscriptionsLevels:
        """The levels API."""
        return SubscriptionsLevels(self._cfg, self._httpx_client)

    @functools.cached_property
    def phases(self) -> SubscriptionsPhases:
        """The phases API."""
        return SubscriptionsPhases(self._cfg, self._httpx_client)

    @functools.cached_property
    def plan_change(self) -> SubscriptionsPlanChange:
        """The plan change API."""
        return SubscriptionsPlanChange(self._cfg, self._httpx_client)

    @functools.cached_property
    def quantities(self) -> SubscriptionsQuantities:
        """The quantities API."""
        return SubscriptionsQuantities(self._cfg, self._httpx_client)

    @functools.cached_property
    def schedule(self) -> SubscriptionsSchedule:
        """The schedule API."""
        return SubscriptionsSchedule(self._cfg, self._httpx_client)

    @functools.cached_property
    def trial(self) -> SubscriptionsTrial:
        """The trial API."""
        return SubscriptionsTrial(self._cfg, self._httpx_client)

    def list(
        self,
        *,
        customer: str | None = None,
        plan: str | None = None,
        status: builtins.list[SubscriptionStatus] | None = None,
        updated_after: datetime | None = None,
        created_after: datetime | None = None,
        created_before: datetime | None = None,
        trial: TrialListParam | TrialListParamLiteral | None = None,
        trial_ends_within_days: int | None = None,
        limit: int | None = None,
        after: str | None = None,
        order: Order | OrderLiteral | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> SubscriptionsListPage:
        """List subscriptions

        The tenant's subscriptions, newest first unless `order=asc`, paged by cursor, without what is
        read on a single one (charges, quantities, add-ons, coupons, schedule).

        :param customer: Only this customer's: its id or external id.
        :param plan: Only those on this plan, by code or id.
        :param status: Only those in one of these statuses: repeat the parameter for several (`?status=active&status=trial_active`).
        :param updated_after: Only those changed after this moment (RFC 3339), to sync changes since a last read. A change can commit under a time earlier than one already read: ask from the latest `updated_at` read minus 5 minutes, and skip what reads again unchanged.
        :param created_after: Only those created after this moment (RFC 3339).
        :param created_before: Only those created before this moment (RFC 3339).
        :param trial: Only those whose trial is ending (running, ending within `trial_ends_within_days`), awaiting a decision or awaiting payment.
        :param trial_ends_within_days: With `trial=ending`: within this many days from today, 1 to 3650; 7 by default.
        :param limit: How many items, 1 to 100; 20 by default.
        :param after: The `next_cursor` of the previous page; omit it for the first page. Send it back as is, with the same filters and `order`: pages never repeat or skip an item as the list changes. A cursor from another list is refused (`422 validation_failed`, `invalid` at `after`).
        :param order: `desc`, newest first (the default), or `asc`, oldest first."""

        def fetch(page_param: str | None) -> SubscriptionList:
            response = self._request(
                ApiRequest(
                    method="get",
                    path="/api/v2/subscriptions",
                    query_params=serialize_query_params(
                        {
                            "customer": customer,
                            "plan": plan,
                            "status": status,
                            "updated_after": updated_after,
                            "created_after": created_after,
                            "created_before": created_before,
                            "trial": trial,
                            "trial_ends_within_days": trial_ends_within_days,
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
            return decode_response(response, SubscriptionList)

        paging = CursorPaging[SubscriptionList, SubscriptionSummary](
            items=lambda body: body.data,
            has_more=lambda body: body.has_more,
            next_cursor=lambda body: body.next_cursor,
        )
        return SubscriptionsListPage._first(fetch, after, paging)

    def create(
        self,
        *,
        customer: str,
        plan: str,
        idempotency_key: str,
        activation: Activation | ActivationLiteral | str | None = None,
        add_ons: t.Sequence[CreateSubscriptionAddOn | CreateSubscriptionAddOnParam]
        | None = None,
        billing_day_anchor: int | None | Unset = UNSET,
        charges: CreateCharges | CreateChargesParam | None = None,
        coupons: builtins.list[str] | None = None,
        currency: str | None | Unset = UNSET,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        entitlement_overrides: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None = None,
        external_id: str | None | Unset = UNSET,
        invoicing: InvoicingInput | InvoicingInputParam | None = None,
        levels: dict[str, Decimal] | None = None,
        minimum: SubscriptionMinimumInput
        | SubscriptionMinimumInputParam
        | None
        | Unset = UNSET,
        offer: SubscriptionOfferInput
        | SubscriptionOfferInputParam
        | None
        | Unset = UNSET,
        option: str | None | Unset = UNSET,
        payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET,
        phases: t.Sequence[CreatePhase | CreatePhaseParam] | None | Unset = UNSET,
        portal: SubscriptionPortalInput
        | SubscriptionPortalInputParam
        | None
        | Unset = UNSET,
        quantities: dict[str, Decimal] | None = None,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        skip_past_invoices: bool | None = None,
        start_date: date | None | Unset = UNSET,
        term: QuoteTerm | QuoteTermParam | None | Unset = UNSET,
        trial: SubscriptionTrialInput
        | SubscriptionTrialInputParam
        | None
        | Unset = UNSET,
        version: int | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Create a subscription

        Puts a customer on a plan. It is sold in the customer's currency when the plan sells it, else
        in the plan's; a `currency` sent must match. A refused offer or coupon answers its code
        (`already_redeemed`, `not_redeemable`, `not_eligible`, `not_applicable`…) at `/offer` or
        `/coupons/*`. A retry with the same `Idempotency-Key` never creates a second subscription.

        :param activation: What starts it; `on_start` when left out.
        :param add_ons: Add-ons bought with it, 100 at most.
        :param billing_day_anchor: The day of the month periods start on, 1 to 31; the start date's when left out.
        :param charges: How its charges differ from its plan's: prices overridden, charges added or left out.
        :param coupons: Coupons, by id (`cou_…`) or code, 20 at most, each checked as a creation redeems it (a refusal at `/coupons/*`).
        :param currency: What it is sold in (ISO 4217): its customer's, another refused (no need to send it). A customer without one buys in the one sent, required unless the plan bills nothing, and adopts it once billed.
        :param custom_properties: Validated against the tenant's custom property definitions.
        :param customer: The customer's id, or its external id.
        :param end_date: The day it stops renewing and completes; it renews until cancelled when left out.
        :param entitlement_overrides: The subscription's own entitlement rows, above its plan's (`set` only).
        :param external_id: The integrator's own id, unique per tenant, 1 to 255 bytes; paths take it in place of the id. One taken answers `409 code_taken`.
        :param invoicing: How it is invoiced.
        :param levels: The level of each usage-levels charge, by product code, as the usage it includes: `{"api": "10000"}`. The lowest when left out.
        :param minimum: Its minimum: the plan's when left out, none, or its own (Enterprise).
        :param offer: What it is given beside its plan: its trial and grants. Left out, the plan's start offer, nothing when the customer already had it; `plan` or a catalog offer the customer already had is refused (`already_redeemed` at `/offer`).
        :param option: The option's alias; the first the currency sells when left out.
        :param payment_methods: How its invoices are paid; as its invoicing entity offers when left out.
        :param phases: Its phases, in place of its plan version's: the plan's when left out, none when empty. Phases of its own are Enterprise.
        :param plan: The plan, by code or id.
        :param portal: How the customer portal treats it (a plan feature): a portal policy in place of its plan's default, and actions set over the policy. Left out, it follows its plan's default.
        :param quantities: The starting count of each managed quantity its seat charges count, by code: `{"users": "12"}`.
        :param resource: A stored resource of the customer to subscribe for, `{"id": …}` or `{"type": …, "key": …}`; the whole customer when left out.
        :param skip_past_invoices: With a past `start_date`: no invoice for the periods before the current one, which it starts in (a subscription moved from another system). False when left out.
        :param start_date: The day it starts; today when left out. A past date bills the periods since, unless `skip_past_invoices`.
        :param term: Its contract term, in place of its plan version's default (Enterprise): the plan's when left out, none when `null`.
        :param trial: A trial in place of the chosen offer's: none, or one of its own terms. Left out (or `null`), the chosen offer's.
        :param version: A published version's number; the active one when left out.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions",
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CreateSubscription(
                        activation=activation,
                        add_ons=add_ons,
                        billing_day_anchor=billing_day_anchor,
                        charges=charges,
                        coupons=coupons,
                        currency=currency,
                        custom_properties=custom_properties,
                        customer=customer,
                        end_date=end_date,
                        entitlement_overrides=entitlement_overrides,
                        external_id=external_id,
                        invoicing=invoicing,
                        levels=levels,
                        minimum=minimum,
                        offer=offer,
                        option=option,
                        payment_methods=payment_methods,
                        phases=phases,
                        plan=plan,
                        portal=portal,
                        quantities=quantities,
                        resource=resource,
                        skip_past_invoices=skip_past_invoices,
                        start_date=start_date,
                        term=term,
                        trial=trial,
                        version=version,
                    ),
                    CreateSubscription,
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
        return decode_response(response, Subscription)

    def retrieve(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Get a subscription

        By id, or by the external id it was created with."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, Subscription)

    def update(
        self,
        id_or_external_id: str,
        *,
        custom_properties: dict[str, t.Any] | None | Unset = UNSET,
        end_date: date | None | Unset = UNSET,
        entitlement_overrides: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        external_id: str | None | Unset = UNSET,
        invoicing: InvoicingPatch | InvoicingPatchParam | None | Unset = UNSET,
        payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET,
        resource: ResourceName | ResourceNameParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Update a subscription

        A JSON merge patch: a field left out is unchanged, `null` clears it. `custom_properties`
        merge; `entitlement_overrides` is replaced whole; the resource changes only before
        activation. An end date inside a billed period is a cancellation on that date. A refused
        patch changes nothing. Change the plan, charges and seats through the change endpoints.

        :param custom_properties: Merged into the subscription's, validated against the tenant's custom property definitions.
        :param end_date: The day it stops renewing and completes; `null`: it renews until cancelled. Only what is not billed yet moves: a date after today that cuts no period already billed (a date inside one is a cancellation on that date: `POST …/cancel`). Refused while a cancellation is scheduled, or a change on or after the date.
        :param entitlement_overrides: The subscription's own entitlement rows, written whole (`set` only): a row read back the same keeps its id and history, one changed gets a successor, one left out is revoked. `[]` revokes them all.
        :param external_id: The integrator's own id, unique per tenant; `null` clears it.
        :param invoicing: Its invoicing terms from now on, merged field by field.
        :param payment_methods: How its invoices are paid from now on, replaced whole; `null`: as its invoicing entity offers.
        :param resource: A stored resource of the customer to subscribe for, `{"id": …}` or `{"type": …, "key": …}`; `null`: the whole customer. Only before the subscription is active."""
        response = self._request(
            ApiRequest(
                method="patch",
                path="/api/v2/subscriptions/{id_or_external_id}",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    UpdateSubscription(
                        custom_properties=custom_properties,
                        end_date=end_date,
                        entitlement_overrides=entitlement_overrides,
                        external_id=external_id,
                        invoicing=invoicing,
                        payment_methods=payment_methods,
                        resource=resource,
                    ),
                    UpdateSubscription,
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
        return decode_response(response, Subscription)

    def activate(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Activate a subscription

        Starts a subscription created with `activation: manual`, as its start date would have: it
        opens its first period and bills it, unless a free trial defers billing to the trial's end.
        The change result names the invoice issued, if any. An `Idempotency-Key` is required.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/activate",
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
        return decode_response(response, ChangeResult)

    def cancel(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str,
        end_term_early: EndTermEarly | EndTermEarlyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Cancel a subscription

        `immediate` (the period settles through now), at `period_end`, or on a `date` (today or
        later, not after the subscription's end). An immediate cancellation answers the final invoice
        and its credit note. A new cancellation replaces a scheduled one; `POST …/cancel/revoke`
        revokes it. An ended subscription is refused (`409`). Dated before the day its contract term
        lets it end, a lock-in refuses it (`409`) unless `end_term_early` gives the reason; a term
        with an early-termination fee bills it on the final invoice and keeps the period billed in
        advance.

        :param end_term_early: Ends the contract term early: a cancellation dated before the first day its term lets the subscription end, which a lock-in (`at_term_end`) refuses without it (`409`). Recorded with its reason on the subscription's activity. Refused when the term lets the subscription end then (`422`).
        :param reason: Why it is cancelled, kept with the cancellation; blank reads as none (`end_term_early`'s reason then).
        :param when: Required: `immediate`, `period_end` or `date` (today or later, not after the subscription's own end).
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/cancel",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    CancelSubscription(
                        end_term_early=end_term_early,
                        reason=reason,
                        when=when,
                    ),
                    CancelSubscription,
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
        return decode_response(response, ChangeResult)

    def preview_cancellation(
        self,
        id_or_external_id: str,
        *,
        end_term_early: EndTermEarly | EndTermEarlyParam | None | Unset = UNSET,
        reason: str | None | Unset = UNSET,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview a cancellation

        When the cancellation would take effect, and what it would issue: the invoice settling the
        period it ends (what was consumed until then) and the credit note giving back the time billed
        in advance after it, each as the facts with the ending laid over them price it. One that
        cannot be priced is left out and named in `missing` (`incomplete: true`). A cancellation
        ending its contract term early reads what that bills (`early_termination`), its fee and the
        milestones it bills on the final invoice; with `end_term_early`, as the operator ends it.

        :param end_term_early: Ends the contract term early: a cancellation dated before the first day its term lets the subscription end, which a lock-in (`at_term_end`) refuses without it (`409`). Recorded with its reason on the subscription's activity. Refused when the term lets the subscription end then (`422`).
        :param reason: Why it is cancelled, kept with the cancellation; blank reads as none (`end_term_early`'s reason then).
        :param when: Required: `immediate`, `period_end` or `date` (today or later, not after the subscription's own end)."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/cancel/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    CancelSubscription(
                        end_term_early=end_term_early,
                        reason=reason,
                        when=when,
                    ),
                    CancelSubscription,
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
        return decode_response(response, ChangePreview)

    def revoke_cancellation(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Revoke a cancellation

        Withdraws the cancellation waiting for its date: the subscription renews again. The same as
        `DELETE …/schedule/{id}` with the cancellation's id, without reading the schedule first.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/cancel/revoke",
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
        return decode_response(response, Subscription)

    def end_grant(
        self,
        id_or_external_id: str,
        id: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """End a subscription's grant

        Ends one grant of the subscription's offer now:
        - a discount stops applying to invoices finalized from now; issued ones keep it;
        - credit ends, the rest lapsing as at expiry;
        - an entitlement or a dated add-on's free window ends today.

        Sends `offer.grant_ended` once, reason `revoked`. On a subscription not started, a grant that
        applied nothing yet is refused (`not_applicable`): cancel the subscription instead.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/grants/{id}/end",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, Subscription)

    def apply_offer(
        self,
        id_or_external_id: str,
        *,
        offer: str,
        idempotency_key: str,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Subscription:
        """Apply an offer to a subscription

        Plan feature.

        Gives a running subscription (active or in its trial, no cancellation or plan change pending)
        a catalog offer's grants now: from today, its discounts from the next period, the period in
        course billed as it is. Refused for an offer with a trial, one the subscription has, one the
        customer was already given, or discounts that would start after the subscription's end.

        :param offer: The catalog offer, by code or id.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/offers",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    ApplyOffer(
                        offer=offer,
                    ),
                    ApplyOffer,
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
        return decode_response(response, Subscription)

    def retrieve_upcoming_invoice(
        self,
        id_or_external_id: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> UpcomingInvoice:
        """Get a subscription's upcoming invoice

        The next invoice as it would be issued today; nothing is written. It holds the next period's
        fixed charges, this period's usage so far, discounts, tax and any scheduled change. Applied
        credit is an estimate. For where usage is heading, read the subscription's usage
        (`projected_costs`). Counts towards the usage reads' rate limit."""
        response = self._request(
            ApiRequest(
                method="get",
                path="/api/v2/subscriptions/{id_or_external_id}/upcoming-invoice",
                path_params={
                    "id_or_external_id": id_or_external_id,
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
        return decode_response(response, UpcomingInvoice)


class SubscriptionsWithRawResponse:
    """The methods of :class:`Subscriptions`, returning an :class:`APIResponse`."""

    def __init__(self, resource: Subscriptions) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource.list)
        self.create = to_raw_response_wrapper(resource.create)
        self.retrieve = to_raw_response_wrapper(resource.retrieve)
        self.update = to_raw_response_wrapper(resource.update)
        self.activate = to_raw_response_wrapper(resource.activate)
        self.cancel = to_raw_response_wrapper(resource.cancel)
        self.preview_cancellation = to_raw_response_wrapper(
            resource.preview_cancellation
        )
        self.revoke_cancellation = to_raw_response_wrapper(resource.revoke_cancellation)
        self.end_grant = to_raw_response_wrapper(resource.end_grant)
        self.apply_offer = to_raw_response_wrapper(resource.apply_offer)
        self.retrieve_upcoming_invoice = to_raw_response_wrapper(
            resource.retrieve_upcoming_invoice
        )

    @property
    def amendments(self) -> SubscriptionsAmendmentsWithRawResponse:
        """The amendments API."""
        return SubscriptionsAmendmentsWithRawResponse(self._resource.amendments)

    @property
    def coupons(self) -> SubscriptionsCouponsWithRawResponse:
        """The coupons API."""
        return SubscriptionsCouponsWithRawResponse(self._resource.coupons)

    @property
    def levels(self) -> SubscriptionsLevelsWithRawResponse:
        """The levels API."""
        return SubscriptionsLevelsWithRawResponse(self._resource.levels)

    @property
    def phases(self) -> SubscriptionsPhasesWithRawResponse:
        """The phases API."""
        return SubscriptionsPhasesWithRawResponse(self._resource.phases)

    @property
    def plan_change(self) -> SubscriptionsPlanChangeWithRawResponse:
        """The plan change API."""
        return SubscriptionsPlanChangeWithRawResponse(self._resource.plan_change)

    @property
    def quantities(self) -> SubscriptionsQuantitiesWithRawResponse:
        """The quantities API."""
        return SubscriptionsQuantitiesWithRawResponse(self._resource.quantities)

    @property
    def schedule(self) -> SubscriptionsScheduleWithRawResponse:
        """The schedule API."""
        return SubscriptionsScheduleWithRawResponse(self._resource.schedule)

    @property
    def trial(self) -> SubscriptionsTrialWithRawResponse:
        """The trial API."""
        return SubscriptionsTrialWithRawResponse(self._resource.trial)
