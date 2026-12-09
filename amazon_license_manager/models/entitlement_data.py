from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit_aws_license_manager_operations_api import UnitAwsLicenseManagerOperationsApiOrStr


class EntitlementData(SdkBaseModel):
    name: str = Field(alias="Name")
    """Entitlement data name."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Entitlement data value."""

    unit: UnitAwsLicenseManagerOperationsApiOrStr = Field(alias="Unit")
    """Entitlement data unit."""


class EntitlementDataDict(TypedDict):
    name: str
    value: NotRequired[str]
    unit: UnitAwsLicenseManagerOperationsApiOrStr
