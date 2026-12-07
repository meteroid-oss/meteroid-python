# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset


@dataclasses.dataclass(kw_only=True)
class UpdateRetentionOffer(BaseModel):
    """A merge patch of a retention offer: a field left out is unchanged, `null` clears it
    (`description`, `option`). Its kind is fixed: a field of another kind is refused."""

    coupon: str | None | Unset = UNSET

    description: str | None | Unset = UNSET

    offer: str | None | Unset = UNSET

    option: str | None | Unset = UNSET

    plan: str | None | Unset = UNSET

    title: str | None | Unset = UNSET


class UpdateRetentionOfferParam(t.TypedDict, total=False):
    """The JSON of :class:`UpdateRetentionOffer` as a dict, keyed by its JSON names: methods take either."""

    coupon: str | None

    description: str | None

    offer: str | None

    option: str | None

    plan: str | None

    title: str | None
