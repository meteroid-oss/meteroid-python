# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .add_on_kept import AddOnKept, AddOnKeptParam
from .add_on_removed import AddOnRemoved, AddOnRemovedParam

AddOnEndInput: t.TypeAlias = t.Annotated[
    AddOnRemoved | AddOnKept | UnknownVariant,
    Discriminator(
        "type",
        {
            "remove": AddOnRemoved,
            "keep": AddOnKept,
        },
    ),
]
"""What an add-on given for a window does at its end, as written: `remove`, or `keep` it paid.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""

AddOnEndInputParam: t.TypeAlias = AddOnRemovedParam | AddOnKeptParam
"""The JSON of a :data:`AddOnEndInput` variant as a dict, its `type` naming it: methods take either."""
