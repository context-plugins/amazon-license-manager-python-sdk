from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_configuration import LicenseConfiguration, LicenseConfigurationDict


class ListLicenseConfigurationsResponse(SdkBaseModel):
    license_configurations: Optional[list[LicenseConfiguration]] = Field(default=UNSET, alias="LicenseConfigurations")
    """Information about the license configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseConfigurationsResponseDict(TypedDict):
    license_configurations: NotRequired[list[LicenseConfigurationDict]]
    next_token: NotRequired[str]
