# this file is @generated
"""Plans draft API."""

from __future__ import annotations

import typing as t
from decimal import Decimal

from .. import models as _models
from ..models import (
    Charge,
    CreatePhase,
    CreditRule,
    EntitlementInput,
    Minimum,
    OptionInput,
    Plan,
    PlanDraft,
    PlanPhase,
    PlanPhasesInput,
    QuoteTerm,
    TermCancellation,
    VersionAddOn,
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
)

if t.TYPE_CHECKING:
    from ..models import (
        ChargeParam,
        CreatePhaseParam,
        CreditRuleParam,
        EntitlementInputParam,
        MinimumParam,
        OptionInputParam,
        PlanPhaseParam,
        TermCancellationParam,
        VersionAddOnParam,
    )


class AsyncPlansDraft(ApiBaseAsync):
    """Plans draft API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncPlansDraftWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncPlansDraftWithRawResponse(self)

    async def update(
        self,
        id_or_code: str,
        *,
        add_ons: t.Sequence[VersionAddOn | VersionAddOnParam] | None = None,
        billing_cycles: int | None | Unset = UNSET,
        charges: t.Sequence[Charge | ChargeParam] | None = None,
        credit_rules: t.Sequence[CreditRule | CreditRuleParam] | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        minimum: Minimum | MinimumParam | None | Unset = UNSET,
        net_terms: int | None = None,
        options: t.Sequence[OptionInput | OptionInputParam] | None = None,
        phases: t.Sequence[PlanPhase | PlanPhaseParam] | None | Unset = UNSET,
        tax_inclusive: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Write the draft

        The whole draft: options, charges, terms and rows. Creates a draft with the next version
        number, or replaces the existing one, keeping its number. Rows left out, the billing day and
        what happens once credit runs out are carried over from the draft, else the active version.
        Sending the same body again is safe.

        :param add_ons: The add-ons a subscription to the version may hold, 100 at most.
        :param billing_cycles: 1 or more; none: until cancelled.
        :param charges: What the version bills, 100 charges at most. Each price names an option by alias, or `*` for every one.
        :param credit_rules: Read-only: taken and ignored, so a version read is written back as is.
        :param currency: The default currency; the first price's when left out.
        :param entitlements: The version's rows (`set`); left out, those of the version replaced are carried over, sent (even `[]`) they replace them.
        :param minimum: A floor on what a subscription is billed each period, in the version's currency.
        :param net_terms: Days an invoice is due after it is issued, 0 to 365; 0 when left out.
        :param options: One "Standard" option when left out; 20 at most.
        :param phases: Taken and ignored, so a version read is written back as is: kept from the version the draft replaces.
        :param tax_inclusive: Its prices include tax; `false` when left out."""
        response = await self._request(
            ApiRequest(
                method="put",
                path="/api/v2/plans/{id_or_code}/draft",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    PlanDraft(
                        add_ons=add_ons,
                        billing_cycles=billing_cycles,
                        charges=charges,
                        credit_rules=credit_rules,
                        currency=currency,
                        entitlements=entitlements,
                        minimum=minimum,
                        net_terms=net_terms,
                        options=options,
                        phases=phases,
                        tax_inclusive=tax_inclusive,
                    ),
                    PlanDraft,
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
        return decode_response(response, Plan)

    async def delete(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Discard the draft

        The plan keeps its published versions; a plan never published goes with its draft."""
        await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/plans/{id_or_code}/draft",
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

    async def update_phases(
        self,
        id_or_code: str,
        *,
        phases: t.Sequence[CreatePhase | CreatePhaseParam],
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Set the draft's phase template

        Plan feature.

        The phases a subscription to the version follows from its billing start, unless its creation
        states its own (`phases` on `POST /subscriptions`): replaced whole, `[]` removes them. Each
        phase starts `offset_months` after the billing start, a whole number of every period its
        charges bill on; it names the version's charges by product code or id (`plan_charge`), or
        those of the plan it or an earlier phase switches to. A seat floor the phase at offset 0 sets
        is restated by each later phase. Subscriptions already created keep their phases; the draft
        written again with `PUT …/draft` keeps the template. A plan sold in several currencies takes no
        amount (a price, a minimum, an add-on's price): set those on each subscription. Phases, and a
        phase minimum, are features of the organization's plan (`403`).

        :param phases: In any order; each `offset_months` once."""
        response = await self._request(
            ApiRequest(
                method="put",
                path="/api/v2/plans/{id_or_code}/draft/phases",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    PlanPhasesInput(
                        phases=phases,
                    ),
                    PlanPhasesInput,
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
        return decode_response(response, Plan)

    async def publish(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Publish the draft

        Makes the draft the active version. A draft reading the same as the active version is
        discarded instead, and the active version returned: `200` either way.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans/{id_or_code}/draft/publish",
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
        return decode_response(response, Plan)

    async def update_term(
        self,
        id_or_code: str,
        *,
        term_months: int,
        auto_renew: bool | None = None,
        cancellation: TermCancellation | TermCancellationParam | None = None,
        notice_days: int | None = None,
        renewal_months: int | None = None,
        uplift_percent: Decimal | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Set the draft's default term

        Plan feature.

        The contract term a subscription to the version signs, unless its creation states its own
        (`term` on `POST /subscriptions`): its length and renewal a whole number of every period the
        version's charges bill on, its notice shorter than the term. The draft written again with
        `PUT …/draft` keeps it. Needs contract terms; a lock-in or an early-termination fee, full
        contract terms (`403`).

        :param auto_renew: True when left out.
        :param cancellation: When it may be cancelled before its term ends; `anytime` when left out.
        :param notice_days: Days before a term's end an opt-out is still accepted, fewer than the term lasts (28 days a month of `term_months`); 0 when left out.
        :param renewal_months: Each renewal's length, 1 to 120; `term_months` when left out.
        :param term_months: 1 to 120, a whole number of every period its charges bill on.
        :param uplift_percent: The price rise at each renewal, in percent."""
        response = await self._request(
            ApiRequest(
                method="put",
                path="/api/v2/plans/{id_or_code}/draft/term",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    QuoteTerm(
                        auto_renew=auto_renew,
                        cancellation=t.cast("TermCancellation | None", cancellation),
                        notice_days=notice_days,
                        renewal_months=renewal_months,
                        term_months=term_months,
                        uplift_percent=uplift_percent,
                    ),
                    QuoteTerm,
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
        return decode_response(response, Plan)

    async def delete_term(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Remove the draft's default term

        Plan feature.

        Subscriptions to the version then run until cancelled, unless their creation states a term."""
        response = await self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/plans/{id_or_code}/draft/term",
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
        return decode_response(response, Plan)


class AsyncPlansDraftWithRawResponse:
    """The methods of :class:`AsyncPlansDraft`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncPlansDraft) -> None:
        self.update = async_to_raw_response_wrapper(resource.update)
        self.delete = async_to_raw_response_wrapper(resource.delete)
        self.update_phases = async_to_raw_response_wrapper(resource.update_phases)
        self.publish = async_to_raw_response_wrapper(resource.publish)
        self.update_term = async_to_raw_response_wrapper(resource.update_term)
        self.delete_term = async_to_raw_response_wrapper(resource.delete_term)


class PlansDraft(ApiBaseSync):
    """Plans draft API."""

    @property
    def with_raw_response(self) -> PlansDraftWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return PlansDraftWithRawResponse(self)

    def update(
        self,
        id_or_code: str,
        *,
        add_ons: t.Sequence[VersionAddOn | VersionAddOnParam] | None = None,
        billing_cycles: int | None | Unset = UNSET,
        charges: t.Sequence[Charge | ChargeParam] | None = None,
        credit_rules: t.Sequence[CreditRule | CreditRuleParam] | None | Unset = UNSET,
        currency: str | None | Unset = UNSET,
        entitlements: t.Sequence[EntitlementInput | EntitlementInputParam]
        | None
        | Unset = UNSET,
        minimum: Minimum | MinimumParam | None | Unset = UNSET,
        net_terms: int | None = None,
        options: t.Sequence[OptionInput | OptionInputParam] | None = None,
        phases: t.Sequence[PlanPhase | PlanPhaseParam] | None | Unset = UNSET,
        tax_inclusive: bool | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Write the draft

        The whole draft: options, charges, terms and rows. Creates a draft with the next version
        number, or replaces the existing one, keeping its number. Rows left out, the billing day and
        what happens once credit runs out are carried over from the draft, else the active version.
        Sending the same body again is safe.

        :param add_ons: The add-ons a subscription to the version may hold, 100 at most.
        :param billing_cycles: 1 or more; none: until cancelled.
        :param charges: What the version bills, 100 charges at most. Each price names an option by alias, or `*` for every one.
        :param credit_rules: Read-only: taken and ignored, so a version read is written back as is.
        :param currency: The default currency; the first price's when left out.
        :param entitlements: The version's rows (`set`); left out, those of the version replaced are carried over, sent (even `[]`) they replace them.
        :param minimum: A floor on what a subscription is billed each period, in the version's currency.
        :param net_terms: Days an invoice is due after it is issued, 0 to 365; 0 when left out.
        :param options: One "Standard" option when left out; 20 at most.
        :param phases: Taken and ignored, so a version read is written back as is: kept from the version the draft replaces.
        :param tax_inclusive: Its prices include tax; `false` when left out."""
        response = self._request(
            ApiRequest(
                method="put",
                path="/api/v2/plans/{id_or_code}/draft",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    PlanDraft(
                        add_ons=add_ons,
                        billing_cycles=billing_cycles,
                        charges=charges,
                        credit_rules=credit_rules,
                        currency=currency,
                        entitlements=entitlements,
                        minimum=minimum,
                        net_terms=net_terms,
                        options=options,
                        phases=phases,
                        tax_inclusive=tax_inclusive,
                    ),
                    PlanDraft,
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
        return decode_response(response, Plan)

    def delete(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> None:
        """Discard the draft

        The plan keeps its published versions; a plan never published goes with its draft."""
        self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/plans/{id_or_code}/draft",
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

    def update_phases(
        self,
        id_or_code: str,
        *,
        phases: t.Sequence[CreatePhase | CreatePhaseParam],
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Set the draft's phase template

        Plan feature.

        The phases a subscription to the version follows from its billing start, unless its creation
        states its own (`phases` on `POST /subscriptions`): replaced whole, `[]` removes them. Each
        phase starts `offset_months` after the billing start, a whole number of every period its
        charges bill on; it names the version's charges by product code or id (`plan_charge`), or
        those of the plan it or an earlier phase switches to. A seat floor the phase at offset 0 sets
        is restated by each later phase. Subscriptions already created keep their phases; the draft
        written again with `PUT …/draft` keeps the template. A plan sold in several currencies takes no
        amount (a price, a minimum, an add-on's price): set those on each subscription. Phases, and a
        phase minimum, are features of the organization's plan (`403`).

        :param phases: In any order; each `offset_months` once."""
        response = self._request(
            ApiRequest(
                method="put",
                path="/api/v2/plans/{id_or_code}/draft/phases",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    PlanPhasesInput(
                        phases=phases,
                    ),
                    PlanPhasesInput,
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
        return decode_response(response, Plan)

    def publish(
        self,
        id_or_code: str,
        *,
        idempotency_key: str | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Publish the draft

        Makes the draft the active version. A draft reading the same as the active version is
        discarded instead, and the active version returned: `200` either way.

        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/plans/{id_or_code}/draft/publish",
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
        return decode_response(response, Plan)

    def update_term(
        self,
        id_or_code: str,
        *,
        term_months: int,
        auto_renew: bool | None = None,
        cancellation: TermCancellation | TermCancellationParam | None = None,
        notice_days: int | None = None,
        renewal_months: int | None = None,
        uplift_percent: Decimal | None = None,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Set the draft's default term

        Plan feature.

        The contract term a subscription to the version signs, unless its creation states its own
        (`term` on `POST /subscriptions`): its length and renewal a whole number of every period the
        version's charges bill on, its notice shorter than the term. The draft written again with
        `PUT …/draft` keeps it. Needs contract terms; a lock-in or an early-termination fee, full
        contract terms (`403`).

        :param auto_renew: True when left out.
        :param cancellation: When it may be cancelled before its term ends; `anytime` when left out.
        :param notice_days: Days before a term's end an opt-out is still accepted, fewer than the term lasts (28 days a month of `term_months`); 0 when left out.
        :param renewal_months: Each renewal's length, 1 to 120; `term_months` when left out.
        :param term_months: 1 to 120, a whole number of every period its charges bill on.
        :param uplift_percent: The price rise at each renewal, in percent."""
        response = self._request(
            ApiRequest(
                method="put",
                path="/api/v2/plans/{id_or_code}/draft/term",
                path_params={
                    "id_or_code": id_or_code,
                },
                json_body=to_json_value(
                    QuoteTerm(
                        auto_renew=auto_renew,
                        cancellation=t.cast("TermCancellation | None", cancellation),
                        notice_days=notice_days,
                        renewal_months=renewal_months,
                        term_months=term_months,
                        uplift_percent=uplift_percent,
                    ),
                    QuoteTerm,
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
        return decode_response(response, Plan)

    def delete_term(
        self,
        id_or_code: str,
        *,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> Plan:
        """Remove the draft's default term

        Plan feature.

        Subscriptions to the version then run until cancelled, unless their creation states a term."""
        response = self._request(
            ApiRequest(
                method="delete",
                path="/api/v2/plans/{id_or_code}/draft/term",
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
        return decode_response(response, Plan)


class PlansDraftWithRawResponse:
    """The methods of :class:`PlansDraft`, returning an :class:`APIResponse`."""

    def __init__(self, resource: PlansDraft) -> None:
        self.update = to_raw_response_wrapper(resource.update)
        self.delete = to_raw_response_wrapper(resource.delete)
        self.update_phases = to_raw_response_wrapper(resource.update_phases)
        self.publish = to_raw_response_wrapper(resource.publish)
        self.update_term = to_raw_response_wrapper(resource.update_term)
        self.delete_term = to_raw_response_wrapper(resource.delete_term)
