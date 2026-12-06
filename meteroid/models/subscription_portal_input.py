# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .portal_actions import PortalActions, PortalActionsParam
    from .portal_policy_id import PortalPolicyId


@dataclasses.dataclass(kw_only=True)
class SubscriptionPortalInput(BaseModel):
    """How the customer portal treats a new subscription (a plan feature)."""

    actions: PortalActions | PortalActionsParam | None = None
    """Actions set for this subscription over the policy it follows; an action left out is as
    the policy sets it."""

    policy_id: PortalPolicyId | None | Unset = UNSET
    """A portal policy of yours, `ppol_…`, in place of its plan's default; the plan's default
    when left out."""


class SubscriptionPortalInputParam(t.TypedDict, total=False):
    """The JSON of :class:`SubscriptionPortalInput` as a dict, keyed by its JSON names: methods take either."""

    actions: PortalActions | PortalActionsParam
    """Actions set for this subscription over the policy it follows; an action left out is as
    the policy sets it."""

    policy_id: PortalPolicyId | None
    """A portal policy of yours, `ppol_…`, in place of its plan's default; the plan's default
    when left out."""
