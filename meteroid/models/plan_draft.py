# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .charge import Charge, ChargeParam
    from .credit_rule import CreditRule, CreditRuleParam
    from .entitlement_input import EntitlementInput, EntitlementInputParam
    from .minimum import Minimum, MinimumParam
    from .option_input import OptionInput, OptionInputParam
    from .plan_phase import PlanPhase, PlanPhaseParam
    from .quote_term import QuoteTerm, QuoteTermParam
    from .version_add_on import VersionAddOn, VersionAddOnParam
    from .version_status import VersionStatus, VersionStatusLiteral


@dataclasses.dataclass(kw_only=True)
class PlanDraft(BaseModel):
    """The full desired state of a draft."""

    add_ons: t.Sequence[VersionAddOn | VersionAddOnParam] | None = None
    """The add-ons a subscription to the version may hold, 100 at most."""

    billing_cycles: int | None | Unset = UNSET
    """1 or more; none: until cancelled."""

    charges: t.Sequence[Charge | ChargeParam] | None = None
    """What the version bills, 100 charges at most. Each price names an option by alias, or
    `*` for every one."""

    credit_rules: t.Sequence[CreditRule | CreditRuleParam] | None | Unset = UNSET
    """Read-only: taken and ignored, so a version read is written back as is."""

    currency: str | None | Unset = UNSET
    """The default currency; the first price's when left out."""

    entitlements: (
        t.Sequence[EntitlementInput | EntitlementInputParam] | None | Unset
    ) = UNSET
    """The version's rows (`set`); left out, those of the version replaced are carried over,
    sent (even `[]`) they replace them."""

    minimum: Minimum | MinimumParam | None | Unset = UNSET
    """A floor on what a subscription is billed each period, in the version's currency."""

    net_terms: int | None = None
    """Days an invoice is due after it is issued, 0 to 365; 0 when left out."""

    number: int | None | Unset = UNSET
    """The version's own, read-only: taken and ignored, so a version read is written back as is."""

    options: t.Sequence[OptionInput | OptionInputParam] | None = None
    """One "Standard" option when left out; 20 at most."""

    phases: t.Sequence[PlanPhase | PlanPhaseParam] | None | Unset = UNSET
    """Taken and ignored, so a version read is written back as is: written with
    `PUT …/draft/phases`, and kept from the version the draft replaces."""

    status: VersionStatus | VersionStatusLiteral | str | None | Unset = UNSET
    """The version's own, read-only: taken and ignored, so a version read is written back as is."""

    tax_inclusive: bool | None = None
    """Its prices include tax; `false` when left out."""

    term: QuoteTerm | QuoteTermParam | None | Unset = UNSET
    """Taken and ignored, so a version read is written back as is: written with
    `PUT …/draft/term`, and kept from the version the draft replaces."""


class PlanDraftParam(t.TypedDict, total=False):
    """The JSON of :class:`PlanDraft` as a dict, keyed by its JSON names: methods take either."""

    add_ons: t.Sequence[VersionAddOn | VersionAddOnParam]
    """The add-ons a subscription to the version may hold, 100 at most."""

    billing_cycles: int | None
    """1 or more; none: until cancelled."""

    charges: t.Sequence[Charge | ChargeParam]
    """What the version bills, 100 charges at most. Each price names an option by alias, or
    `*` for every one."""

    credit_rules: t.Sequence[CreditRule | CreditRuleParam] | None
    """Read-only: taken and ignored, so a version read is written back as is."""

    currency: str | None
    """The default currency; the first price's when left out."""

    entitlements: t.Sequence[EntitlementInput | EntitlementInputParam] | None
    """The version's rows (`set`); left out, those of the version replaced are carried over,
    sent (even `[]`) they replace them."""

    minimum: Minimum | MinimumParam | None
    """A floor on what a subscription is billed each period, in the version's currency."""

    net_terms: int
    """Days an invoice is due after it is issued, 0 to 365; 0 when left out."""

    options: t.Sequence[OptionInput | OptionInputParam]
    """One "Standard" option when left out; 20 at most."""

    phases: t.Sequence[PlanPhase | PlanPhaseParam] | None
    """Taken and ignored, so a version read is written back as is: written with
    `PUT …/draft/phases`, and kept from the version the draft replaces."""

    tax_inclusive: bool
    """Its prices include tax; `false` when left out."""
