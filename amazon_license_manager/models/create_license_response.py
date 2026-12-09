from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_license_manager_license_api import StatusAwsLicenseManagerLicenseApiOrStr


class CreateLicenseResponse(SdkBaseModel):
    license_arn: Optional[str] = Field(default=UNSET, alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""

    status: Optional[StatusAwsLicenseManagerLicenseApiOrStr] = Field(default=UNSET, alias="Status")
    """License status."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """License version."""


class CreateLicenseResponseDict(TypedDict):
    license_arn: NotRequired[str]
    status: NotRequired[StatusAwsLicenseManagerLicenseApiOrStr]
    version: NotRequired[str]
