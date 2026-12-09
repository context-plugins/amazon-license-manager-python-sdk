from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLicenseConfigurationRequest(SdkBaseModel):
    license_configuration_arn: str = Field(alias="LicenseConfigurationArn")
    """ID of the license configuration."""


class DeleteLicenseConfigurationRequestDict(TypedDict):
    license_configuration_arn: str
