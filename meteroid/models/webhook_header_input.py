# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class WebhookHeaderInput(BaseModel):
    """A custom header to send with every delivery. A sensitive header is write-only:
    it is never returned, and on update sending it without a value keeps its value."""

    name: str

    sensitive: bool | None = None

    value: str | None | Unset = UNSET


class _WebhookHeaderInputParamRequired(t.TypedDict):
    name: str


class WebhookHeaderInputParam(_WebhookHeaderInputParamRequired, total=False):
    """The JSON of :class:`WebhookHeaderInput` as a dict, keyed by its JSON names: methods take either."""

    sensitive: bool

    value: str | None
