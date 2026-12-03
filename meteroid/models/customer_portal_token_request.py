# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .customer_portal_scope import CustomerPortalScope, CustomerPortalScopeLiteral


@dataclasses.dataclass(kw_only=True)
class CustomerPortalTokenRequest(BaseModel):
    """The `CustomerPortalTokenRequest` object."""

    attributes: dict[str, str] | None | Unset = UNSET
    """Attributes of that resource the token asserts, e.g. `{"site.environment": "staging"}`."""

    expires_in_seconds: int | None | Unset = UNSET
    """Token lifetime in seconds. Defaults to 86400 (24 hours).
    Must be between 60 and 2592000 (30 days)."""

    resources: dict[str, str] | None | Unset = UNSET
    """The one resource the token's entitlement checks are for, by one of its type's keys, e.g.
    `{"site_id": "s1"}`. The client API refuses any other; without it, the customer only."""

    scopes: (
        t.Sequence[CustomerPortalScope | CustomerPortalScopeLiteral] | None | Unset
    ) = UNSET
    """Scopes granted to the token. Defaults to `["read", "manage"]`.
    Use `["read"]` for tokens that only read billing state, e.g. to gate features in a browser."""


class CustomerPortalTokenRequestParam(t.TypedDict, total=False):
    """The JSON of :class:`CustomerPortalTokenRequest` as a dict, keyed by its JSON names: methods take either."""

    attributes: dict[str, str] | None
    """Attributes of that resource the token asserts, e.g. `{"site.environment": "staging"}`."""

    expires_in_seconds: int | None
    """Token lifetime in seconds. Defaults to 86400 (24 hours).
    Must be between 60 and 2592000 (30 days)."""

    resources: dict[str, str] | None
    """The one resource the token's entitlement checks are for, by one of its type's keys, e.g.
    `{"site_id": "s1"}`. The client API refuses any other; without it, the customer only."""

    scopes: t.Sequence[CustomerPortalScope | CustomerPortalScopeLiteral] | None
    """Scopes granted to the token. Defaults to `["read", "manage"]`.
    Use `["read"]` for tokens that only read billing state, e.g. to gate features in a browser."""
