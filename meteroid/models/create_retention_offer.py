# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .retention_offer_kind_input import (
        RetentionOfferKindInput,
        RetentionOfferKindInputLiteral,
    )


@dataclasses.dataclass(kw_only=True)
class CreateRetentionOffer(BaseModel):
    """A retention offer. Its kind names what it gives: `coupon` takes `coupon`, `plan_change` takes
    `plan` and optionally `option`, `catalog_offer` takes `offer`, `contact` none of them."""

    kind: RetentionOfferKindInput | RetentionOfferKindInputLiteral

    title: str
    """1 to 120 characters."""

    coupon: str | None | Unset = UNSET
    """A discount coupon, live, by its id or its code."""

    description: str | None | Unset = UNSET
    """1,000 characters at most; empty when left out."""

    offer: str | None | Unset = UNSET
    """An offer of the catalog, live, by its id or its code."""

    option: str | None | Unset = UNSET
    """An option of the plan shown and sold, by alias."""

    plan: str | None | Unset = UNSET
    """A plan with a published version, by its id or its code."""


class _CreateRetentionOfferParamRequired(t.TypedDict):
    kind: RetentionOfferKindInput | RetentionOfferKindInputLiteral

    title: str
    """1 to 120 characters."""


class CreateRetentionOfferParam(_CreateRetentionOfferParamRequired, total=False):
    """The JSON of :class:`CreateRetentionOffer` as a dict, keyed by its JSON names: methods take either."""

    coupon: str | None
    """A discount coupon, live, by its id or its code."""

    description: str | None
    """1,000 characters at most; empty when left out."""

    offer: str | None
    """An offer of the catalog, live, by its id or its code."""

    option: str | None
    """An option of the plan shown and sold, by alias."""

    plan: str | None
    """A plan with a published version, by its id or its code."""
