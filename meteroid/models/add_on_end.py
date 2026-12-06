# this file is @generated
from __future__ import annotations

import typing as t

from ..serialization import Discriminator, UnknownVariant
from .add_on_kept import AddOnKept
from .add_on_removed import AddOnRemoved

AddOnEnd: t.TypeAlias = t.Annotated[
    AddOnRemoved | AddOnKept | UnknownVariant,
    Discriminator(
        "type",
        {
            "remove": AddOnRemoved,
            "keep": AddOnKept,
        },
    ),
]
"""What an add-on given for a window does at its end: `remove`, or `keep` it paid.

Told apart by `type`; a variant this SDK version does not know is an `UnknownVariant`."""
