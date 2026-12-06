# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import UNSET, BaseModel, Unset

if t.TYPE_CHECKING:
    from .notice_waiver_input import NoticeWaiverInput, NoticeWaiverInputParam
    from .term_input import TermInput, TermInputParam


@dataclasses.dataclass(kw_only=True)
class TimelineOpSetTermVariant(BaseModel):
    """The contract term set, its cancellation policy too. Turning renewal off after the
    opt-out deadline needs `waive_notice`, recorded with its reason on the subscription's
    activity."""

    term: TermInput | TermInputParam

    type: t.Literal["set_term"] = "set_term"

    waive_notice: NoticeWaiverInput | NoticeWaiverInputParam | None | Unset = UNSET


class _TimelineOpSetTermVariantParamRequired(t.TypedDict):
    term: TermInput | TermInputParam

    type: t.Literal["set_term"]


class TimelineOpSetTermVariantParam(
    _TimelineOpSetTermVariantParamRequired, total=False
):
    """The JSON of :class:`TimelineOpSetTermVariant` as a dict, keyed by its JSON names: methods take either."""

    waive_notice: NoticeWaiverInput | NoticeWaiverInputParam | None
