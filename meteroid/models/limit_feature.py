# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .limit_counted_by import LimitCountedBy, LimitCountedByLiteral
    from .policy import Policy, PolicyParam


@dataclasses.dataclass(kw_only=True)
class LimitFeature(BaseModel):
    """A limit on usage."""

    counted_by: LimitCountedBy

    type: t.Literal["limit"] = "limit"
    """`limit`: names this variant of `FeatureType`."""

    credit_unit: str | None = None
    """`credits` only: the credit unit whose balance is the limit, by code (id or code on input)."""

    metric: str | None = None
    """`events` only: the metric counted, by code (id or code on input)."""

    per_unit_of: str | None = None
    """A managed quantity, by code (id or code on input): the limit is then per unit a
    subscription holds ("5 projects per seat"), as an add-on's rows count per instance."""

    policy: Policy | None = None
    """Always read; on create, left out: `{resets: billing_cycle, at_limit: deny}` from events,
    `{resets: never, at_limit: deny_new}` by the app and from credits (`allow_and_bill` from
    credits outside the Enterprise edition). From credits, `at_limit` is `deny_new` (deny
    access at zero, Enterprise edition: `credit_deny_needs_enterprise` otherwise) or
    `allow_and_bill` (allow overage: usage priced in the unit is invoiced past zero); the
    features counted from one credit unit make the same choice (`credit_rule_disagreement`
    otherwise)."""


class _LimitFeatureParamRequired(t.TypedDict):
    counted_by: LimitCountedBy | LimitCountedByLiteral | str

    type: t.Literal["limit"]
    """`limit`: names this variant of `FeatureType`."""


class LimitFeatureParam(_LimitFeatureParamRequired, total=False):
    """The JSON of :class:`LimitFeature` as a dict, keyed by its JSON names: methods take either."""

    credit_unit: str
    """`credits` only: the credit unit whose balance is the limit, by code (id or code on input)."""

    metric: str
    """`events` only: the metric counted, by code (id or code on input)."""

    per_unit_of: str
    """A managed quantity, by code (id or code on input): the limit is then per unit a
    subscription holds ("5 projects per seat"), as an add-on's rows count per instance."""

    policy: Policy | PolicyParam
    """Always read; on create, left out: `{resets: billing_cycle, at_limit: deny}` from events,
    `{resets: never, at_limit: deny_new}` by the app and from credits (`allow_and_bill` from
    credits outside the Enterprise edition). From credits, `at_limit` is `deny_new` (deny
    access at zero, Enterprise edition: `credit_deny_needs_enterprise` otherwise) or
    `allow_and_bill` (allow overage: usage priced in the unit is invoiced past zero); the
    features counted from one credit unit make the same choice (`credit_rule_disagreement`
    otherwise)."""
