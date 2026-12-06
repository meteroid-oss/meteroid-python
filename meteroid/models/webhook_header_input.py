# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class WebhookHeaderInput(BaseModel):
    """A header to send with every delivery. A sensitive one is write-only; in a patch, one sent
    without a value keeps the value it has."""

    name: str
    """The header's name, unique ignoring case. Meteroid sets `webhook-*`, `svix-*`,
    `proxy-*`, `content-type`, `user-agent` and the connection's headers (`host`,
    `content-length`…): those are refused."""

    sensitive: bool | None = None
    """Write-only: its value is stored encrypted and never read back."""

    value: str | None | Unset = UNSET
    """Its value, without a line break. Required, but on a sensitive header of a patch, where
    leaving it out keeps the value it has."""


class _WebhookHeaderInputParamRequired(t.TypedDict):
    name: str
    """The header's name, unique ignoring case. Meteroid sets `webhook-*`, `svix-*`,
    `proxy-*`, `content-type`, `user-agent` and the connection's headers (`host`,
    `content-length`…): those are refused."""


class WebhookHeaderInputParam(_WebhookHeaderInputParamRequired, total=False):
    """The JSON of :class:`WebhookHeaderInput` as a dict, keyed by its JSON names: methods take either."""

    sensitive: bool
    """Write-only: its value is stored encrypted and never read back."""

    value: str | None
    """Its value, without a line break. Required, but on a sensitive header of a patch, where
    leaving it out keeps the value it has."""
