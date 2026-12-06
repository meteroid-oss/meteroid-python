# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .acquisition_motion import AcquisitionMotion, AcquisitionMotionLiteral


@dataclasses.dataclass(kw_only=True)
class Acquisition(BaseModel):
    """Where the customer came from. The first touch (`source` to `touched_at`) is kept as first
    written: a later write leaves a recorded touch unchanged. `motion` and `partner` take the
    latest value."""

    campaign: str | None = None
    """The campaign, as `utm_campaign`."""

    content: str | None = None
    """The ad or link variant, as `utm_content`."""

    landing_page: str | None = None
    """The first page visited."""

    medium: str | None = None
    """The channel, as `utm_medium` (`cpc`, `email`)."""

    motion: AcquisitionMotion | None = None
    """Self-serve, sales or partner. Left out, the activation infers it: partner when a partner
    is recorded, sales with a quote or when created in the dashboard, self-serve when created
    by a checkout, unknown otherwise."""

    partner: str | None = None
    """The partner or marketplace that brought the customer."""

    referrer: str | None = None
    """The referring URL."""

    source: str | None = None
    """Where the visit came from, as `utm_source` (`google`, `newsletter`)."""

    term: str | None = None
    """The paid keyword, as `utm_term`."""

    touched_at: str | None = None
    """When the first touch happened (RFC 3339); when it was recorded if left out."""


class AcquisitionParam(t.TypedDict, total=False):
    """The JSON of :class:`Acquisition` as a dict, keyed by its JSON names: methods take either."""

    campaign: str | None
    """The campaign, as `utm_campaign`."""

    content: str | None
    """The ad or link variant, as `utm_content`."""

    landing_page: str | None
    """The first page visited."""

    medium: str | None
    """The channel, as `utm_medium` (`cpc`, `email`)."""

    motion: AcquisitionMotion | AcquisitionMotionLiteral | str | None
    """Self-serve, sales or partner. Left out, the activation infers it: partner when a partner
    is recorded, sales with a quote or when created in the dashboard, self-serve when created
    by a checkout, unknown otherwise."""

    partner: str | None
    """The partner or marketplace that brought the customer."""

    referrer: str | None
    """The referring URL."""

    source: str | None
    """Where the visit came from, as `utm_source` (`google`, `newsletter`)."""

    term: str | None
    """The paid keyword, as `utm_term`."""

    touched_at: str | None
    """When the first touch happened (RFC 3339); when it was recorded if left out."""
