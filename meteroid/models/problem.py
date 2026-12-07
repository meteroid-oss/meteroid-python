# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .field_error import FieldError
    from .problem_code import ProblemCode


@dataclasses.dataclass(kw_only=True)
class Problem(BaseModel):
    """An RFC 9457 problem: every v2 error answers one, as `application/problem+json`."""

    code: ProblemCode
    """What went wrong; branch on it, not on `title` or `detail`."""

    status: int
    """The HTTP status of the response."""

    title: str
    """A short summary of the kind of problem, the same for every problem of its `code`."""

    type: str
    """A URI naming the kind of problem, documented per `code`:
    `https://docs.meteroid.com/api/v2/errors/``."""

    detail: str | None = None
    """What went wrong with this request, in English, for a person to read; it may change at any
    time."""

    errors: list[FieldError] | None = None
    """The fields refused, each at its path; absent when the problem is not a field's."""

    id: str | None = None
    """With `written_not_read_back` or `idempotency_response_not_kept`: the resource the write
    made or changed, when it named one."""

    request_id: str | None = None
    """The id of the request, as in the `Request-Id` header: quote it to support."""
