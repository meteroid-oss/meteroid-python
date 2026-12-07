# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .duration_input import DurationInput, DurationInputParam
    from .offer_grant_from import OfferGrantFrom, OfferGrantFromLiteral


@dataclasses.dataclass(kw_only=True)
class OfferGrantWindowInput(BaseModel):
    """When a grant applies, as written. A discount counts from `billing_start`, for `months` or
    `forever`; credit from either, for `days`, `months` or `forever`; an entitlement from either,
    for any duration; an add-on from `start`, `until_billing_starts` or for `months`."""

    _JSON_KEYS: t.ClassVar[t.Mapping[str, str]] = {
        "from_": "from",
    }

    duration: DurationInput | DurationInputParam

    from_: OfferGrantFrom | OfferGrantFromLiteral | str


_OfferGrantWindowInputParamRequired = t.TypedDict(
    "_OfferGrantWindowInputParamRequired",
    {
        "duration": "DurationInput | DurationInputParam",
        "from": "OfferGrantFrom | OfferGrantFromLiteral | str",
    },
)


class _OfferGrantWindowInputParamOptional(t.TypedDict, total=False):
    pass


class OfferGrantWindowInputParam(
    _OfferGrantWindowInputParamRequired, _OfferGrantWindowInputParamOptional
):
    """The JSON of :class:`OfferGrantWindowInput` as a dict, keyed by its JSON names: methods take either."""
