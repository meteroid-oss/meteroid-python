# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .portal_actions import PortalActions
    from .portal_policy_id import PortalPolicyId


@dataclasses.dataclass(kw_only=True)
class SubscriptionPortal(BaseModel):
    """How the customer portal treats the subscription: its own portal policy, if any, and the
    actions it sets over the policy it follows."""

    actions: PortalActions
    """The actions it sets over the policy; the others are as the policy sets them."""

    policy_id: PortalPolicyId | None
    """Its own portal policy, `ppol_…`; null when it follows its plan's default."""

    access: PortalActions | None = None
    """What the customer may do in the portal, every action: its policy with `actions` over it.
    Answered by the single read (`GET /subscriptions/{id_or_external_id}`) only."""
