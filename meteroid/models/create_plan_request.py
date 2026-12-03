# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .billing_config import BillingConfig, BillingConfigParam
    from .credit_exhausted_rule import CreditExhaustedRule, CreditExhaustedRuleParam
    from .entitlement_spec_request import (
        EntitlementSpecRequest,
        EntitlementSpecRequestParam,
    )
    from .plan_add_on_input import PlanAddOnInput, PlanAddOnInputParam
    from .plan_status_enum import PlanStatusEnum, PlanStatusEnumLiteral
    from .plan_type_enum import PlanTypeEnum, PlanTypeEnumLiteral
    from .price_component_input import PriceComponentInput, PriceComponentInputParam
    from .product_family_id import ProductFamilyId
    from .resource_type_id import ResourceTypeId
    from .trial_config import TrialConfig, TrialConfigParam


@dataclasses.dataclass(kw_only=True)
class CreatePlanRequest(BaseModel):
    """The `CreatePlanRequest` object."""

    components: t.Sequence[PriceComponentInput | PriceComponentInputParam]

    currency: str

    name: str

    plan_type: PlanTypeEnum | PlanTypeEnumLiteral

    product_family_id: ProductFamilyId

    status: PlanStatusEnum | PlanStatusEnumLiteral

    add_ons: t.Sequence[PlanAddOnInput | PlanAddOnInputParam] | None = None

    billing: BillingConfig | BillingConfigParam | None | Unset = UNSET

    credit_exhausted_rule: (
        CreditExhaustedRule | CreditExhaustedRuleParam | None | Unset
    ) = UNSET
    """What usage does once the credit it draws on runs out. Omitted, the version takes the
    default when it is published: `pause` when it grants credit or prices usage in a credit
    unit, `invoice` otherwise."""

    description: str | None | Unset = UNSET

    entitlements: (
        t.Sequence[EntitlementSpecRequest | EntitlementSpecRequestParam] | None
    ) = None
    """Entitlements to attach to this plan's version. Replacing a published plan creates a
    new version, and entitlements belong to a version, so passing them here keeps them
    attached to whichever version the call produces."""

    self_service_rank: int | None | Unset = UNSET

    sold_for_resource_type_id: ResourceTypeId | None | Unset = UNSET
    """The resource type its subscriptions are for; omit for the customer."""

    tax_inclusive: bool | None = None
    """The plan's amounts are quoted tax-included ("9.99 incl. VAT"): tax is carved out of
    them at invoice time instead of being added on top, so the customer pays the quoted
    price whatever rate applies. A customer who bears no tax (reverse charge, exempt,
    export) still pays it in full. Defaults to `false`."""

    trial: TrialConfig | TrialConfigParam | None | Unset = UNSET


class _CreatePlanRequestParamRequired(t.TypedDict):
    components: t.Sequence[PriceComponentInput | PriceComponentInputParam]

    currency: str

    name: str

    plan_type: PlanTypeEnum | PlanTypeEnumLiteral

    product_family_id: ProductFamilyId

    status: PlanStatusEnum | PlanStatusEnumLiteral


class CreatePlanRequestParam(_CreatePlanRequestParamRequired, total=False):
    """The JSON of :class:`CreatePlanRequest` as a dict, keyed by its JSON names: methods take either."""

    add_ons: t.Sequence[PlanAddOnInput | PlanAddOnInputParam]

    billing: BillingConfig | BillingConfigParam | None

    credit_exhausted_rule: CreditExhaustedRule | CreditExhaustedRuleParam | None
    """What usage does once the credit it draws on runs out. Omitted, the version takes the
    default when it is published: `pause` when it grants credit or prices usage in a credit
    unit, `invoice` otherwise."""

    description: str | None

    entitlements: t.Sequence[EntitlementSpecRequest | EntitlementSpecRequestParam]
    """Entitlements to attach to this plan's version. Replacing a published plan creates a
    new version, and entitlements belong to a version, so passing them here keeps them
    attached to whichever version the call produces."""

    self_service_rank: int | None

    sold_for_resource_type_id: ResourceTypeId | None
    """The resource type its subscriptions are for; omit for the customer."""

    tax_inclusive: bool
    """The plan's amounts are quoted tax-included ("9.99 incl. VAT"): tax is carved out of
    them at invoice time instead of being added on top, so the customer pays the quoted
    price whatever rate applies. A customer who bears no tax (reverse charge, exempt,
    export) still pays it in full. Defaults to `false`."""

    trial: TrialConfig | TrialConfigParam | None
