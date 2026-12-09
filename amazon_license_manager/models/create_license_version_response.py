from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_available import StatusAvailableOrStr


class CreateLicenseVersionResponse(SdkBaseModel):
    license_arn: Optional[str] = Field(default=UNSET, alias="LicenseArn")
    """License ARN."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """New version of the license."""

    status: Optional[StatusAvailableOrStr] = Field(default=UNSET, alias="Status")
    """License status."""


class CreateLicenseVersionResponseDict(TypedDict):
    license_arn: NotRequired[str]
    version: NotRequired[str]
    status: NotRequired[StatusAvailableOrStr]
