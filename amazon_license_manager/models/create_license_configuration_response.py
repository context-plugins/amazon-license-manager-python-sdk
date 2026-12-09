from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLicenseConfigurationResponse(SdkBaseModel):
    license_configuration_arn: Optional[str] = Field(default=UNSET, alias="LicenseConfigurationArn")
    """Amazon Resource Name (ARN) of the license configuration."""


class CreateLicenseConfigurationResponseDict(TypedDict):
    license_configuration_arn: NotRequired[str]
