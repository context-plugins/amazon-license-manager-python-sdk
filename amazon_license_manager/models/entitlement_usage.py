from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit_entitlement_usage import UnitEntitlementUsageOrStr


class EntitlementUsage(SdkBaseModel):
    name: str = Field(alias="Name")
    """Entitlement usage name."""

    consumed_value: str = Field(alias="ConsumedValue")
    """Resource usage consumed."""

    max_count: Optional[str] = Field(default=UNSET, alias="MaxCount")
    """Maximum entitlement usage count."""

    unit: UnitEntitlementUsageOrStr = Field(alias="Unit")
    """Entitlement usage unit."""


class EntitlementUsageDict(TypedDict):
    name: str
    consumed_value: str
    max_count: NotRequired[str]
    unit: UnitEntitlementUsageOrStr
