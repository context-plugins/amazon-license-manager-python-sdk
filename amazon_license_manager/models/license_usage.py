from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entitlement_usage import EntitlementUsage, EntitlementUsageDict


class LicenseUsage(SdkBaseModel):
    entitlement_usages: Optional[list[EntitlementUsage]] = Field(default=UNSET, alias="EntitlementUsages")
    """License entitlement usages."""


class LicenseUsageDict(TypedDict):
    entitlement_usages: NotRequired[list[EntitlementUsageDict]]
