# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class TrialSwitchesInput(BaseModel):
    """The subscription moves to `plan` at the trial's end, as written."""

    plan: str
    """The plan, by code or id."""

    type: t.Literal["switch"] = "switch"
    """`switch`: names this variant of `TrialAtEndInput`."""

    option: str | None = None
    """The option, by alias; left out, the plan change picks it as one naming none."""

    version: int | None = None
    """A published version's number; the active one when left out."""


class _TrialSwitchesInputParamRequired(t.TypedDict):
    plan: str
    """The plan, by code or id."""

    type: t.Literal["switch"]
    """`switch`: names this variant of `TrialAtEndInput`."""


class TrialSwitchesInputParam(_TrialSwitchesInputParamRequired, total=False):
    """The JSON of :class:`TrialSwitchesInput` as a dict, keyed by its JSON names: methods take either."""

    option: str | None
    """The option, by alias; left out, the plan change picks it as one naming none."""

    version: int | None
    """A published version's number; the active one when left out."""
