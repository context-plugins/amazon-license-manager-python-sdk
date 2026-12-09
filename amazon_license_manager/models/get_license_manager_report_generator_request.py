from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLicenseManagerReportGeneratorRequest(SdkBaseModel):
    license_manager_report_generator_arn: str = Field(alias="LicenseManagerReportGeneratorArn")
    """Amazon Resource Name (ARN) of the report generator."""


class GetLicenseManagerReportGeneratorRequestDict(TypedDict):
    license_manager_report_generator_arn: str
