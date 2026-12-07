# this file is @generated
import typing as t

from ..serialization import StrEnum


class Edition(StrEnum):
    """The software serving the API."""

    OSS = "oss"
    ENTERPRISE = "enterprise"
    CLOUD = "cloud"


EditionLiteral: t.TypeAlias = t.Literal["oss", "enterprise", "cloud"]
"""The values of :class:`Edition`, which arguments take as plain strings too."""
