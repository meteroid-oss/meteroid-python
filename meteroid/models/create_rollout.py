# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t
from decimal import Decimal

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .rollout_customers_input import (
        RolloutCustomersInput,
        RolloutCustomersInputParam,
    )
    from .rollout_kind import RolloutKind, RolloutKindLiteral
    from .rollout_settings_input import RolloutSettingsInput, RolloutSettingsInputParam


@dataclasses.dataclass(kw_only=True)
class CreateRollout(BaseModel):
    """The `CreateRollout` object."""

    kind: RolloutKind | RolloutKindLiteral | str

    name: str
    """1 to 200 characters."""

    source_plan: str
    """The plan whose live subscriptions move, by id or code."""

    currencies: list[str] | None = None
    """Only the subscriptions in these currencies; empty: every currency."""

    customers: RolloutCustomersInput | RolloutCustomersInputParam | None | Unset = UNSET

    index_percent: Decimal | None | Unset = UNSET
    """An indexation's percent: more than -100, at most 100, not 0."""

    retire_source: bool | None = None
    """A plan move archiving its source plan when scheduled; false by default."""

    settings: RolloutSettingsInput | RolloutSettingsInputParam | None | Unset = UNSET

    source_versions: list[int] | None = None
    """Its versions whose subscriptions move; empty: every version but the target."""

    target_plan: str | None | Unset = UNSET
    """A move's plan, by id or code: the source plan when left out (a version move)."""

    target_version: int | None | Unset = UNSET
    """A move's published version of `target_plan`; its latest when left out."""


class _CreateRolloutParamRequired(t.TypedDict):
    kind: RolloutKind | RolloutKindLiteral | str

    name: str
    """1 to 200 characters."""

    source_plan: str
    """The plan whose live subscriptions move, by id or code."""


class CreateRolloutParam(_CreateRolloutParamRequired, total=False):
    """The JSON of :class:`CreateRollout` as a dict, keyed by its JSON names: methods take either."""

    currencies: list[str]
    """Only the subscriptions in these currencies; empty: every currency."""

    customers: RolloutCustomersInput | RolloutCustomersInputParam | None

    index_percent: Decimal | None
    """An indexation's percent: more than -100, at most 100, not 0."""

    retire_source: bool
    """A plan move archiving its source plan when scheduled; false by default."""

    settings: RolloutSettingsInput | RolloutSettingsInputParam | None

    source_versions: list[int]
    """Its versions whose subscriptions move; empty: every version but the target."""

    target_plan: str | None
    """A move's plan, by id or code: the source plan when left out (a version move)."""

    target_version: int | None
    """A move's published version of `target_plan`; its latest when left out."""
