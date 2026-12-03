# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel


@dataclasses.dataclass(kw_only=True)
class ElectronicAddress(BaseModel):
    """BT-34 / BT-49 — where a party receives e-invoices."""

    scheme: str
    """CEF EAS scheme: `0225` for the French e-invoicing directory, `0088` for a GLN,
    `EM` for an email."""

    value: str
    """The address under the scheme. For `0225`: the SIREN, optionally followed by
    `_`-separated parts such as a SIRET and a routing code."""


class ElectronicAddressParam(t.TypedDict):
    """The JSON of :class:`ElectronicAddress` as a dict, keyed by its JSON names: methods take either."""

    scheme: str
    """CEF EAS scheme: `0225` for the French e-invoicing directory, `0088` for a GLN,
    `EM` for an email."""

    value: str
    """The address under the scheme. For `0225`: the SIREN, optionally followed by
    `_`-separated parts such as a SIRET and a routing code."""
