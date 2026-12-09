from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_configuration import LicenseConfiguration, LicenseConfigurationDict


class ListLicenseConfigurationsForOrganizationResponse(SdkBaseModel):
    license_configurations: Optional[list[LicenseConfiguration]] = Field(default=UNSET, alias="LicenseConfigurations")
    """License configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseConfigurationsForOrganizationResponseDict(TypedDict):
    license_configurations: NotRequired[list[LicenseConfigurationDict]]
    next_token: NotRequired[str]
