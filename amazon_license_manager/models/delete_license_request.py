from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLicenseRequest(SdkBaseModel):
    license_arn: str = Field(alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""

    source_version: str = Field(alias="SourceVersion")
    """Current version of the license."""


class DeleteLicenseRequestDict(TypedDict):
    license_arn: str
    source_version: str
