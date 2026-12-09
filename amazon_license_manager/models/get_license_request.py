from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetLicenseRequest(SdkBaseModel):
    license_arn: str = Field(alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """License version."""


class GetLicenseRequestDict(TypedDict):
    license_arn: str
    version: NotRequired[str]
