from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLicenseUsageRequest(SdkBaseModel):
    license_arn: str = Field(alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""


class GetLicenseUsageRequestDict(TypedDict):
    license_arn: str
