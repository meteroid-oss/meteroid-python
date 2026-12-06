# this file is @generated
import typing as t

from ..serialization import StrEnum


class SignatureLevel(StrEnum):
    """How a signer proves who they are: `simple` by the link sent to them; `verified` also by a
    code sent to their email or phone."""

    SIMPLE = "simple"
    VERIFIED = "verified"


SignatureLevelLiteral: t.TypeAlias = t.Literal["simple", "verified"]
"""The values of :class:`SignatureLevel`, which arguments take as plain strings too."""
