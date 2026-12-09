from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .license_conversion_context import LicenseConversionContext, LicenseConversionContextDict


class CreateLicenseConversionTaskForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource you are converting the license type for."""

    source_license_context: LicenseConversionContext = Field(alias="SourceLicenseContext")
    destination_license_context: LicenseConversionContext = Field(alias="DestinationLicenseContext")


class CreateLicenseConversionTaskForResourceRequestDict(TypedDict):
    resource_arn: str
    source_license_context: LicenseConversionContextDict
    destination_license_context: LicenseConversionContextDict
