# this file is @generated
from __future__ import annotations

import dataclasses
import typing as t

from ..serialization import BaseModel

if t.TYPE_CHECKING:
    from .bank_account_id import BankAccountId


@dataclasses.dataclass(kw_only=True)
class BankTransferPaymentMethodConfig(BaseModel):
    """The `BankTransferPaymentMethodConfig` object."""

    type: t.Literal["bank_transfer"] = "bank_transfer"

    account_id: BankAccountId | None = None


class _BankTransferPaymentMethodConfigParamRequired(t.TypedDict):
    type: t.Literal["bank_transfer"]


class BankTransferPaymentMethodConfigParam(
    _BankTransferPaymentMethodConfigParamRequired, total=False
):
    """The JSON of :class:`BankTransferPaymentMethodConfig` as a dict, keyed by its JSON names: methods take either."""

    account_id: BankAccountId | None
