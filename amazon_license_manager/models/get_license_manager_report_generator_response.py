from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_generator import ReportGenerator, ReportGeneratorDict


class GetLicenseManagerReportGeneratorResponse(SdkBaseModel):
    report_generator: Optional[ReportGenerator] = Field(default=UNSET, alias="ReportGenerator")


class GetLicenseManagerReportGeneratorResponseDict(TypedDict):
    report_generator: NotRequired[ReportGeneratorDict]
