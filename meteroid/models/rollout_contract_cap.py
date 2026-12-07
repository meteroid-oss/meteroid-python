# this file is @generated
import typing as t

from ..serialization import StrEnum


class RolloutContractCap(StrEnum):
    """What a contract's increase is capped by: `contract_uplift` (its term's own, none without
    one) or `rollout_cap` (`cap_percent`)."""

    CONTRACT_UPLIFT = "contract_uplift"
    ROLLOUT_CAP = "rollout_cap"


RolloutContractCapLiteral: t.TypeAlias = t.Literal["contract_uplift", "rollout_cap"]
"""The values of :class:`RolloutContractCap`, which arguments take as plain strings too."""
