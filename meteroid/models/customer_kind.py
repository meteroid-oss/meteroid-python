# this file is @generated
import typing as t

from ..serialization import StrEnum


class CustomerKind(StrEnum):
    """A company, or a person (B2C): a person is named by `first_name` and `last_name`, and needs a
    billing country. `company`: a business, named by `name` (the default); `individual`: a person,
    whose `name` is made of `first_name` and `last_name`."""

    COMPANY = "company"
    INDIVIDUAL = "individual"


CustomerKindLiteral: t.TypeAlias = t.Literal["company", "individual"]
"""The values of :class:`CustomerKind`, which arguments take as plain strings too."""
