from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLicenseConfigurationRequest(SdkBaseModel):
    license_configuration_arn: str = Field(alias="LicenseConfigurationArn")
    """Amazon Resource Name (ARN) of the license configuration."""


class GetLicenseConfigurationRequestDict(TypedDict):
    license_configuration_arn: str
