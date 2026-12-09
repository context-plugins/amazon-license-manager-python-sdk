from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit_entitlement import UnitEntitlementOrStr


class EntitlementAwsLicenseManagerOperationsApi(SdkBaseModel):
    name: str = Field(alias="Name")
    """Entitlement name."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Entitlement resource. Use only if the unit is None."""

    max_count: Optional[int] = Field(default=UNSET, alias="MaxCount")
    """Maximum entitlement count. Use if the unit is not None."""

    overage: Optional[bool] = Field(default=UNSET, alias="Overage")
    """Indicates whether overages are allowed."""

    unit: UnitEntitlementOrStr = Field(alias="Unit")
    """Entitlement unit."""

    allow_check_in: Optional[bool] = Field(default=UNSET, alias="AllowCheckIn")
    """Indicates whether check-ins are allowed."""


class EntitlementAwsLicenseManagerOperationsApiDict(TypedDict):
    name: str
    value: NotRequired[str]
    max_count: NotRequired[int]
    overage: NotRequired[bool]
    unit: UnitEntitlementOrStr
    allow_check_in: NotRequired[bool]
