from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLicenseManagerReportGeneratorResponse(SdkBaseModel):
    license_manager_report_generator_arn: Optional[str] = Field(default=UNSET, alias="LicenseManagerReportGeneratorArn")
    """The Amazon Resource Name (ARN) of the new report generator."""


class CreateLicenseManagerReportGeneratorResponseDict(TypedDict):
    license_manager_report_generator_arn: NotRequired[str]
