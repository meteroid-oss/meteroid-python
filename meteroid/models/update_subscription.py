# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import date

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .entitlement_input import EntitlementInput, EntitlementInputParam
    from .invoicing_patch import InvoicingPatch, InvoicingPatchParam
    from .payment_methods import PaymentMethods, PaymentMethodsParam
    from .resource_name import ResourceName, ResourceNameParam


@dataclasses.dataclass(kw_only=True)
class UpdateSubscription(BaseModel):
    """A merge patch: a field left out is unchanged, `null` clears it."""

    custom_properties: dict[str, t.Any] | None | Unset = UNSET
    """Merged into the subscription's, validated against the tenant's custom property
    definitions."""

    end_date: date | None | Unset = UNSET
    """The day it stops renewing and completes; `null`: it renews until cancelled. Only what is
    not billed yet moves: a date after today that cuts no period already billed (a date inside
    one is a cancellation on that date: `POST …/cancel`). Refused while a cancellation is
    scheduled, or a change on or after the date."""

    entitlement_overrides: (
        t.Sequence[EntitlementInput | EntitlementInputParam] | None | Unset
    ) = UNSET
    """The subscription's own entitlement rows, written whole (`set` only): a row read back the
    same keeps its id and history, one changed gets a successor, one left out is revoked.
    `[]` revokes them all."""

    external_id: str | None | Unset = UNSET
    """The integrator's own id, unique per tenant; `null` clears it."""

    invoicing: InvoicingPatch | InvoicingPatchParam | None | Unset = UNSET
    """Its invoicing terms from now on, merged field by field."""

    payment_methods: PaymentMethods | PaymentMethodsParam | None | Unset = UNSET
    """How its invoices are paid from now on, replaced whole; `null`: as its invoicing entity
    offers."""

    resource: ResourceName | ResourceNameParam | None | Unset = UNSET
    """A stored resource of the customer to subscribe for, `{"id": …}` or
    `{"type": …, "key": …}`; `null`: the whole customer. Only before the subscription is active."""


class UpdateSubscriptionParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateSubscription` as a dict, keyed by its JSON names: methods take either."""

    custom_properties: dict[str, t.Any] | None
    """Merged into the subscription's, validated against the tenant's custom property
    definitions."""

    end_date: date | None
    """The day it stops renewing and completes; `null`: it renews until cancelled. Only what is
    not billed yet moves: a date after today that cuts no period already billed (a date inside
    one is a cancellation on that date: `POST …/cancel`). Refused while a cancellation is
    scheduled, or a change on or after the date."""

    entitlement_overrides: t.Sequence[EntitlementInput | EntitlementInputParam] | None
    """The subscription's own entitlement rows, written whole (`set` only): a row read back the
    same keeps its id and history, one changed gets a successor, one left out is revoked.
    `[]` revokes them all."""

    external_id: str | None
    """The integrator's own id, unique per tenant; `null` clears it."""

    invoicing: InvoicingPatch | InvoicingPatchParam | None
    """Its invoicing terms from now on, merged field by field."""

    payment_methods: PaymentMethods | PaymentMethodsParam | None
    """How its invoices are paid from now on, replaced whole; `null`: as its invoicing entity
    offers."""

    resource: ResourceName | ResourceNameParam | None
    """A stored resource of the customer to subscribe for, `{"id": …}` or
    `{"type": …, "key": …}`; `null`: the whole customer. Only before the subscription is active."""
