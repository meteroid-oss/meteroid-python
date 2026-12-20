# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .portal_scope import PortalScope, PortalScopeLiteral
    from .resource_name import ResourceName, ResourceNameParam


@dataclasses.dataclass(kw_only=True)
class CreatePortalToken(BaseModel):
    """The token asked for; the body may be left out (a day, every scope)."""

    attributes: dict[str, str] | None = None
    """The attributes it may assert, `{"site.environment": "staging"}`."""

    expires_in: int | None | Unset = UNSET
    """Lifetime in seconds, 60 to 2592000 (30 days); a day by default."""

    resource: ResourceName | ResourceNameParam | None | Unset = UNSET
    """The one resource a browser holding the token may check and read the entitlements of
    (`{"id": …}` or `{"type": …, "key": …}`); without it, the customer only."""

    return_url: str | None | Unset = UNSET
    """Your page to send the customer back to after a payment provider's own page (adding a card
    or a mandate, paying an invoice), with `meteroid_status=succeeded|processing|failed|canceled`.
    A hint for your UI: confirm through the API or a webhook. Without it, the customer stays on
    the portal. An embedded portal ignores it: its tab closes and the embed reports the outcome."""

    scopes: t.Sequence[PortalScope | PortalScopeLiteral] | None | Unset = UNSET
    """Every scope by default; `["read"]` for a token that only reads, e.g. to gate features in
    a browser."""


class CreatePortalTokenParam(t.TypedDict, total=False):
    """The JSON of :class:`CreatePortalToken` as a dict, keyed by its JSON names: methods take either."""

    attributes: dict[str, str]
    """The attributes it may assert, `{"site.environment": "staging"}`."""

    expires_in: int | None
    """Lifetime in seconds, 60 to 2592000 (30 days); a day by default."""

    resource: ResourceName | ResourceNameParam | None
    """The one resource a browser holding the token may check and read the entitlements of
    (`{"id": …}` or `{"type": …, "key": …}`); without it, the customer only."""

    return_url: str | None
    """Your page to send the customer back to after a payment provider's own page (adding a card
    or a mandate, paying an invoice), with `meteroid_status=succeeded|processing|failed|canceled`.
    A hint for your UI: confirm through the API or a webhook. Without it, the customer stays on
    the portal. An embedded portal ignores it: its tab closes and the embed reports the outcome."""

    scopes: t.Sequence[PortalScope | PortalScopeLiteral] | None
    """Every scope by default; `["read"]` for a token that only reads, e.g. to gate features in
    a browser."""
