# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .portal_access import PortalAccess, PortalAccessLiteral


@dataclasses.dataclass(kw_only=True)
class PortalActions(BaseModel):
    """What the customer may do with the subscription in the customer portal, by action; an action
    left out is as the portal policy sets it."""

    add_seats: PortalAccess | None = None
    """Adding seats."""

    buy_add_ons: PortalAccess | None = None
    """Buying an add-on, or more of one."""

    cancel: PortalAccess | None = None
    """Cancelling the subscription."""

    change_levels: PortalAccess | None = None
    """Changing the level of a usage-levels charge; a lower level is a downgrade too."""

    downgrade: PortalAccess | None = None
    """Changing to a lower plan."""

    remove_add_ons: PortalAccess | None = None
    """Removing an add-on, or some of it."""

    remove_seats: PortalAccess | None = None
    """Removing seats."""

    switch_option: PortalAccess | None = None
    """Changing to another option of its plan, e.g. monthly to annual."""

    upgrade: PortalAccess | None = None
    """Changing to a higher plan."""


class PortalActionsParam(t.TypedDict, total=False):
    """The JSON of :class:`PortalActions` as a dict, keyed by its JSON names: methods take either."""

    add_seats: PortalAccess | PortalAccessLiteral | str
    """Adding seats."""

    buy_add_ons: PortalAccess | PortalAccessLiteral | str
    """Buying an add-on, or more of one."""

    cancel: PortalAccess | PortalAccessLiteral | str
    """Cancelling the subscription."""

    change_levels: PortalAccess | PortalAccessLiteral | str
    """Changing the level of a usage-levels charge; a lower level is a downgrade too."""

    downgrade: PortalAccess | PortalAccessLiteral | str
    """Changing to a lower plan."""

    remove_add_ons: PortalAccess | PortalAccessLiteral | str
    """Removing an add-on, or some of it."""

    remove_seats: PortalAccess | PortalAccessLiteral | str
    """Removing seats."""

    switch_option: PortalAccess | PortalAccessLiteral | str
    """Changing to another option of its plan, e.g. monthly to annual."""

    upgrade: PortalAccess | PortalAccessLiteral | str
    """Changing to a higher plan."""
