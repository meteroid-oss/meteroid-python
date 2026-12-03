# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from datetime import datetime

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .available_parameters import AvailableParameters
    from .credit_exhausted_rule import CreditExhaustedRule
    from .currency import Currency
    from .entitlement import Entitlement
    from .minimum_commitment import MinimumCommitment
    from .plan_id import PlanId
    from .plan_option import PlanOption
    from .plan_status_enum import PlanStatusEnum
    from .plan_type_enum import PlanTypeEnum
    from .plan_version_id import PlanVersionId
    from .price_component import PriceComponent
    from .product_family import ProductFamily
    from .resource_type_id import ResourceTypeId
    from .trial_config import TrialConfig


@dataclasses.dataclass(kw_only=True)
class Plan(BaseModel):
    """The `Plan` object."""

    available_parameters: AvailableParameters

    created_at: datetime

    currency: Currency

    id: PlanId

    name: str

    net_terms: int

    plan_type: PlanTypeEnum

    price_components: list[PriceComponent]

    product_family: ProductFamily

    status: PlanStatusEnum

    tax_inclusive: bool
    """The plan's amounts are quoted tax-included ("9.99 incl. VAT"): tax is carved out of
    them at invoice time instead of being added on top, so the customer pays the quoted
    price whatever rate applies. A customer who bears no tax (reverse charge, exempt,
    export) still pays it in full. Defaults to `false`."""

    version: int

    version_id: PlanVersionId

    billing_cycles: int | None = None

    credit_exhausted_rule: CreditExhaustedRule | None = None
    """What usage does once the credit it draws on runs out. Absent on a draft whose rule was not
    chosen yet: publishing sets the default (`pause` when the version grants credit or prices
    usage in a credit unit, `invoice` otherwise)."""

    description: str | None = None

    entitlements: list[Entitlement] | None = None

    issues_license: bool | None = None
    """Subscriptions to this plan are issued a software license automatically."""

    minimum_commitment: MinimumCommitment | None = None
    """Plan-level minimum commitment. When a billing period's charges in scope, before discounts,
    total less than `minimum_commitment.amount`, the invoice that closes the period adds a
    "Minimum commitment" true-up line for the difference. A partial period is prorated by day."""

    options: list[PlanOption] | None = None
    """What a buyer picks when buying the plan, e.g. "Annual"; the first is the default. Pass an
    option's `alias` as `option` when creating a subscription or a checkout session."""

    period_start_day: int | None = None

    self_service_rank: int | None = None

    sold_for_resource_type_id: ResourceTypeId | None = None
    """The resource type its subscriptions are for; absent for the customer. A mismatch at
    subscription creation is a warning, never a refusal."""

    trial: TrialConfig | None = None
