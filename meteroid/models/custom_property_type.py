# this file is @generated
import typing as t

from ..serialization import StrEnum


class CustomPropertyType(StrEnum):
    """What a property's value is: `text`, `number`, `boolean`, `date` (`YYYY-MM-DD`), `datetime`
    (RFC 3339), `single_select` (one of `config.options`), `multi_select` (some of them), `json`
    (any JSON value), `url` or `email`."""

    TEXT = "text"
    NUMBER = "number"
    BOOLEAN = "boolean"
    DATE = "date"
    DATETIME = "datetime"
    SINGLE_SELECT = "single_select"
    MULTI_SELECT = "multi_select"
    JSON = "json"
    URL = "url"
    EMAIL = "email"


CustomPropertyTypeLiteral: t.TypeAlias = t.Literal[
    "text",
    "number",
    "boolean",
    "date",
    "datetime",
    "single_select",
    "multi_select",
    "json",
    "url",
    "email",
]
"""The values of :class:`CustomPropertyType`, which arguments take as plain strings too."""
