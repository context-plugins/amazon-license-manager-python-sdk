from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_usage import LicenseUsage, LicenseUsageDict


class GetLicenseUsageResponse(SdkBaseModel):
    license_usage: Optional[LicenseUsage] = Field(default=UNSET, alias="LicenseUsage")


class GetLicenseUsageResponseDict(TypedDict):
    license_usage: NotRequired[LicenseUsageDict]
