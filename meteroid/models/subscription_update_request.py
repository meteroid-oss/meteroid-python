# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .payment_methods_config import PaymentMethodsConfig, PaymentMethodsConfigParam
    from .usage_filter import UsageFilter, UsageFilterParam


@dataclasses.dataclass(kw_only=True)
class SubscriptionUpdateRequest(BaseModel):
    """The `SubscriptionUpdateRequest` object."""

    auto_advance_invoices: bool | None | Unset = UNSET
    """If false, invoices will stay in Draft until manually reviewed and finalized."""

    charge_automatically: bool | None | Unset = UNSET
    """Automatically try to charge the customer's configured payment method on finalize."""

    custom_properties: t.Any = None
    """Partial update of custom property values (merge; send a key with `null` to remove it).
    Validated against the tenant's `SUBSCRIPTION` property definitions. Omit to leave unchanged."""

    invoice_memo: str | None | Unset = UNSET
    """Default memo for invoices"""

    net_terms: int | None | Unset = UNSET
    """Payment terms in days (0 = due on issue)"""

    payment_methods_config: (
        PaymentMethodsConfig | PaymentMethodsConfigParam | None | Unset
    ) = UNSET
    """Payment methods configuration (Online, BankTransfer, or External)"""

    purchase_order: str | None | Unset = UNSET
    """Purchase order number"""

    resource_id: str | None | Unset = UNSET
    """Omit to leave the resource unchanged; `null` subscribes for the whole customer. Only
    before the subscription is active."""

    usage_filter: UsageFilter | UsageFilterParam | None | Unset = UNSET
    """Deprecated, use `resource_id`: the resource as a filter, as on create; `null` for the
    whole customer. Only changed before the subscription is active."""


class SubscriptionUpdateRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`SubscriptionUpdateRequest` as a dict, keyed by its JSON names: methods take either."""

    auto_advance_invoices: bool | None
    """If false, invoices will stay in Draft until manually reviewed and finalized."""

    charge_automatically: bool | None
    """Automatically try to charge the customer's configured payment method on finalize."""

    custom_properties: t.Any
    """Partial update of custom property values (merge; send a key with `null` to remove it).
    Validated against the tenant's `SUBSCRIPTION` property definitions. Omit to leave unchanged."""

    invoice_memo: str | None
    """Default memo for invoices"""

    net_terms: int | None
    """Payment terms in days (0 = due on issue)"""

    payment_methods_config: PaymentMethodsConfig | PaymentMethodsConfigParam | None
    """Payment methods configuration (Online, BankTransfer, or External)"""

    purchase_order: str | None
    """Purchase order number"""

    resource_id: str | None
    """Omit to leave the resource unchanged; `null` subscribes for the whole customer. Only
    before the subscription is active."""

    usage_filter: UsageFilter | UsageFilterParam | None
    """Deprecated, use `resource_id`: the resource as a filter, as on create; `null` for the
    whole customer. Only changed before the subscription is active."""
