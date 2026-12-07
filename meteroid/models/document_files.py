# this file is @generated
from __future__ import annotations

import dataclasses

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class DocumentFiles(BaseModel):
    """The files of an issued document."""

    pdf: bool
    """The PDF is ready: `GET …/pdf`. Generated after the document is issued, so not at once."""

    xml: bool
    """The structured e-invoice (EN 16931 XML) is ready: `GET …/xml`."""
