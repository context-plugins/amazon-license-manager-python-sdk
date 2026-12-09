from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_configuration_association import LicenseConfigurationAssociation, LicenseConfigurationAssociationDict


class ListAssociationsForLicenseConfigurationResponse(SdkBaseModel):
    license_configuration_associations: Optional[list[LicenseConfigurationAssociation]] = Field(
        default=UNSET, alias="LicenseConfigurationAssociations"
    )
    """Information about the associations for the license configuration."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListAssociationsForLicenseConfigurationResponseDict(TypedDict):
    license_configuration_associations: NotRequired[list[LicenseConfigurationAssociationDict]]
    next_token: NotRequired[str]
