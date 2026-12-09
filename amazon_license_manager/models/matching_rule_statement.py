from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MatchingRuleStatement(SdkBaseModel):
    key_to_match: str = Field(alias="KeyToMatch")
    """Key to match. The following keys and are supported when the RuleStatement type is Instance: Platform - The name
    of the platform. Logical operators are EQUALS and NOT_EQUALS. EC2BillingProduct - The billing product code. Logical
    operators are EQUALS and NOT_EQUALS. Possible values are: windows-server-enterprise | windows-byol | rhel |
    rhel-byol | rhel-high-availability | ubuntu-pro | suse-linux | sql-server-standard | sql-server-enterprise.
    MarketPlaceProductCode - The Marketplace product code. Logical operators are EQUALS and NOT_EQUALS. AMIId - The ID
    of the AMI. Logical operators are EQUALS"""

    constraint: str = Field(alias="Constraint")
    """Constraint."""

    value_to_match: list[str] = Field(alias="ValueToMatch")
    """Value to match."""


class MatchingRuleStatementDict(TypedDict):
    key_to_match: str
    constraint: str
    value_to_match: list[str]
