# this file is @generated
"""Subscriptions amendments API."""

from __future__ import annotations

import typing as t

from .. import models as _models
from ..models import (
    AddOnChanges,
    AmendSubscription,
    ChangePreview,
    ChangeResult,
    ChargeChanges,
    When,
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
        AddOnChangesParam,
        ChargeChangesParam,
        WhenParam,
    )


class AsyncSubscriptionsAmendments(ApiBaseAsync):
    """Subscriptions amendments API, for asyncio."""

    @property
    def with_raw_response(self) -> AsyncSubscriptionsAmendmentsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return AsyncSubscriptionsAmendmentsWithRawResponse(self)

    async def create(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str,
        add_ons: AddOnChanges | AddOnChangesParam | None = None,
        charges: ChargeChanges | ChargeChangesParam | None = None,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Amend a subscription

        Changes its charges and add-ons without changing its plan: charges added (each with one price
        in the subscription's currency), repriced (`edit`) or removed by product code; add-ons added,
        held at another quantity or removed by code. `immediate` (prorated) or at `period_end`. An
        immediate change's adjustment invoice carries no coupon: coupons discount period invoices only.
        An `Idempotency-Key` is required.

        :param add_ons: Add-ons added, held at another quantity or removed.
        :param charges: Charges added, repriced or removed.
        :param when: Required: `immediate` or `period_end`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/amendments",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    AmendSubscription(
                        add_ons=add_ons,
                        charges=charges,
                        when=when,
                    ),
                    AmendSubscription,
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

    async def preview(
        self,
        id_or_external_id: str,
        *,
        add_ons: AddOnChanges | AddOnChangesParam | None = None,
        charges: ChargeChanges | ChargeChangesParam | None = None,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview an amendment

        What changing the subscription's charges and add-ons would bill and leave, nothing written:
        the documents it issues and the subscription after it. `when` is required, `immediate` or
        `period_end`. A charge selling credit is refused (`403 feature_not_available`) unless the
        organization's plan includes credit pricing. No `Idempotency-Key` is taken.

        :param add_ons: Add-ons added, held at another quantity or removed.
        :param charges: Charges added, repriced or removed.
        :param when: Required: `immediate` or `period_end`."""
        response = await self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/amendments/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    AmendSubscription(
                        add_ons=add_ons,
                        charges=charges,
                        when=when,
                    ),
                    AmendSubscription,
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


class AsyncSubscriptionsAmendmentsWithRawResponse:
    """The methods of :class:`AsyncSubscriptionsAmendments`, returning an :class:`APIResponse`."""

    def __init__(self, resource: AsyncSubscriptionsAmendments) -> None:
        self.create = async_to_raw_response_wrapper(resource.create)
        self.preview = async_to_raw_response_wrapper(resource.preview)


class SubscriptionsAmendments(ApiBaseSync):
    """Subscriptions amendments API."""

    @property
    def with_raw_response(self) -> SubscriptionsAmendmentsWithRawResponse:
        """These methods, returning an :class:`APIResponse` with the status and headers."""
        return SubscriptionsAmendmentsWithRawResponse(self)

    def create(
        self,
        id_or_external_id: str,
        *,
        idempotency_key: str,
        add_ons: AddOnChanges | AddOnChangesParam | None = None,
        charges: ChargeChanges | ChargeChangesParam | None = None,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangeResult:
        """Amend a subscription

        Changes its charges and add-ons without changing its plan: charges added (each with one price
        in the subscription's currency), repriced (`edit`) or removed by product code; add-ons added,
        held at another quantity or removed by code. `immediate` (prorated) or at `period_end`. An
        immediate change's adjustment invoice carries no coupon: coupons discount period invoices only.
        An `Idempotency-Key` is required.

        :param add_ons: Add-ons added, held at another quantity or removed.
        :param charges: Charges added, repriced or removed.
        :param when: Required: `immediate` or `period_end`.
        :param idempotency_key: Makes a retry safe on operations whose `x-idempotency` is `required` (`400 idempotency_key_required` without it) or `optional`. Kept 24 hours. - Same key and request: the first response is replayed (`Idempotent-Replayed: true`), or `409 idempotency_response_not_kept` if it was not kept (it held a secret, or was larger than 512 KB); read the resource by the problem's `id`. - Same key, other request: `422 idempotency_key_reused`. - First still running: `409 idempotency_request_in_progress`. - First applied, response lost: `409 idempotency_response_lost`; read the resource."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/amendments",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                header_params={
                    "Idempotency-Key": header_value(idempotency_key),
                },
                json_body=to_json_value(
                    AmendSubscription(
                        add_ons=add_ons,
                        charges=charges,
                        when=when,
                    ),
                    AmendSubscription,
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

    def preview(
        self,
        id_or_external_id: str,
        *,
        add_ons: AddOnChanges | AddOnChangesParam | None = None,
        charges: ChargeChanges | ChargeChangesParam | None = None,
        when: When | WhenParam | None | Unset = UNSET,
        extra_headers: t.Mapping[str, str] | None = None,
        extra_query: t.Mapping[str, object] | None = None,
        extra_body: t.Mapping[str, object] | None = None,
        timeout: Timeout | Unset = UNSET,
        max_retries: int | None = None,
    ) -> ChangePreview:
        """Preview an amendment

        What changing the subscription's charges and add-ons would bill and leave, nothing written:
        the documents it issues and the subscription after it. `when` is required, `immediate` or
        `period_end`. A charge selling credit is refused (`403 feature_not_available`) unless the
        organization's plan includes credit pricing. No `Idempotency-Key` is taken.

        :param add_ons: Add-ons added, held at another quantity or removed.
        :param charges: Charges added, repriced or removed.
        :param when: Required: `immediate` or `period_end`."""
        response = self._request(
            ApiRequest(
                method="post",
                path="/api/v2/subscriptions/{id_or_external_id}/amendments/preview",
                path_params={
                    "id_or_external_id": id_or_external_id,
                },
                json_body=to_json_value(
                    AmendSubscription(
                        add_ons=add_ons,
                        charges=charges,
                        when=when,
                    ),
                    AmendSubscription,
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


class SubscriptionsAmendmentsWithRawResponse:
    """The methods of :class:`SubscriptionsAmendments`, returning an :class:`APIResponse`."""

    def __init__(self, resource: SubscriptionsAmendments) -> None:
        self.create = to_raw_response_wrapper(resource.create)
        self.preview = to_raw_response_wrapper(resource.preview)
