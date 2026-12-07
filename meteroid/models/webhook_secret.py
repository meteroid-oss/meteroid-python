# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class WebhookSecret(BaseModel):
    """The secret deliveries are signed with."""

    secret: str
    """`whsec_` and the base64 of 24 random bytes. A Standard Webhooks library takes the whole
    string; by hand, the HMAC-SHA256 key is the decoded part after `whsec_` (see the Webhooks
    tag). Keep it secret: anyone holding it can sign a delivery."""
