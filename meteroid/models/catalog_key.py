# this file is @generated
from __future__ import annotations

import typing as t

from .catalog_ref_input import CatalogRefInput

CatalogKey: t.TypeAlias = str | CatalogRefInput
"""A catalog object named in a write: by its id or its code, or as a response names it
(`{"id": …, "code": …}`, read by its id)."""
