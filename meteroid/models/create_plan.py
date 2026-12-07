# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .plan_draft import PlanDraft, PlanDraftParam
    from .plan_type import PlanType, PlanTypeLiteral


@dataclasses.dataclass(kw_only=True)
class CreatePlan(BaseModel):
    """A plan to create, with its first version as a draft."""

    draft: PlanDraft | PlanDraftParam
    """The first version, a draft."""

    name: str
    """1 to 255 characters."""

    code: str | None | Unset = UNSET
    """Unique per tenant, immutable; the name's slug when left out."""

    description: str | None | Unset = UNSET
    """4,096 characters at most."""

    family: str | None | Unset = UNSET
    """The product family, by code or id; the default family when left out."""

    sold_for: str | None | Unset = UNSET
    """The resource type its subscriptions are for, by code or id; none: the customer."""

    type: PlanType | PlanTypeLiteral | str | None = None
    """`standard` when left out."""


class _CreatePlanParamRequired(t.TypedDict):
    draft: PlanDraft | PlanDraftParam
    """The first version, a draft."""

    name: str
    """1 to 255 characters."""


class CreatePlanParam(_CreatePlanParamRequired, total=False):
    """The JSON of :class:`CreatePlan` as a dict, keyed by its JSON names: methods take either."""

    code: str | None
    """Unique per tenant, immutable; the name's slug when left out."""

    description: str | None
    """4,096 characters at most."""

    family: str | None
    """The product family, by code or id; the default family when left out."""

    sold_for: str | None
    """The resource type its subscriptions are for, by code or id; none: the customer."""

    type: PlanType | PlanTypeLiteral | str
    """`standard` when left out."""
