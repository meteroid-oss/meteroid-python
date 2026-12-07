# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .field_error_code import FieldErrorCode


@dataclasses.dataclass(kw_only=True)
class FieldError(BaseModel):
    """A field the request was refused for."""

    code: FieldErrorCode
    """Why the field is refused."""

    message: str
    """What is wrong with it, in English, for a person to read; it may change at any time."""

    path: str
    """JSON pointer into the request body (`/charges/0/prices/1/model`), or the parameter or
    header name (`limit`, `Idempotency-Key`)."""
