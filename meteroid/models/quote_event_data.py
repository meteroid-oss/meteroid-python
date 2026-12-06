# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .customer_ref import CustomerRef
    from .quote_id import QuoteId
    from .quote_status import QuoteStatus
    from .quote_totals import QuoteTotals
    from .subscription_ref import SubscriptionRef


@dataclasses.dataclass(kw_only=True)
class QuoteEventData(BaseModel):
    """A quote's event: what it observed beside the quote as it reads when the event is processed.
    A quote gone by then is named by its id and customer alone."""

    customer: CustomerRef

    quote: QuoteId
    """The quote's id."""

    custom_properties: dict[str, t.Any] | None = None
    """Values of the tenant's quote properties, by key."""

    hubspot_deal_id: str | None = None

    number: str | None = None

    reason: str | None = None
    """The decline's or the cancellation's reason, or why the conversion failed."""

    status: QuoteStatus | None = None

    subscription: SubscriptionRef | None = None
    """The subscription it created (`quote.converted`), or converted to."""

    totals: QuoteTotals | None = None
