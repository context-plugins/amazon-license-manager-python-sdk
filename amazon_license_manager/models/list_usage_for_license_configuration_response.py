from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_configuration_usage import LicenseConfigurationUsage, LicenseConfigurationUsageDict


class ListUsageForLicenseConfigurationResponse(SdkBaseModel):
    license_configuration_usage_list: Optional[list[LicenseConfigurationUsage]] = Field(
        default=UNSET, alias="LicenseConfigurationUsageList"
    )
    """Information about the license configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListUsageForLicenseConfigurationResponseDict(TypedDict):
    license_configuration_usage_list: NotRequired[list[LicenseConfigurationUsageDict]]
    next_token: NotRequired[str]
