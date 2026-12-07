# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .charge import Charge
    from .credit_rule import CreditRule
    from .entitlement import Entitlement
    from .minimum import Minimum
    from .plan_option import PlanOption
    from .plan_phase import PlanPhase
    from .quote_term import QuoteTerm
    from .version_add_on import VersionAddOn
    from .version_status import VersionStatus


@dataclasses.dataclass(kw_only=True)
class PlanVersion(BaseModel):
    """A version of a plan: its options, charges, terms and rows. A published version never
    changes; a change is written in the draft and published as the next version."""

    add_ons: list[VersionAddOn]
    """The add-ons a subscription to the version may hold."""

    charges: list[Charge]
    """What the version bills, in the order written, each charge in its canonical composition."""

    currency: str
    """The version's default currency: its minimum's, and what it is shown in first. Unused
    for a plan that bills nothing (free, or nothing priced): it is sold in every currency."""

    entitlements: list[Entitlement]
    """The version's rows, canonical."""

    net_terms: int
    """Days an invoice is due after it is issued."""

    number: int
    """1 for the first version, counting up."""

    options: list[PlanOption]
    """By position; the first is the default."""

    status: VersionStatus
    """Draft, active or superseded."""

    tax_inclusive: bool
    """Its prices include tax."""

    billing_cycles: int | None = None
    """How many periods a subscription runs; none: until cancelled."""

    credit_rules: list[CreditRule] | None = None
    """What usage priced in each credit unit its prices refer to does once the customer's credit
    in it runs out. Read only."""

    minimum: Minimum | None = None
    """A floor on what a subscription is billed each period; none: no floor."""

    phases: list[PlanPhase] | None = None
    """Its phase template: the price schedule a subscription to it follows from its billing
    start, unless its creation states its own phases. Absent when none. Written with
    `PUT /plans/{id_or_code}/draft/phases`."""

    term: QuoteTerm | None = None
    """The contract term a subscription to it signs, unless its creation states its own. Absent
    when none. Written with `PUT /plans/{id_or_code}/draft/term`."""
