from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .report_context import ReportContext, ReportContextDict
from .report_frequency import ReportFrequency, ReportFrequencyDict
from .tag_model import TagModel, TagModelDict


class CreateLicenseManagerReportGeneratorRequest(SdkBaseModel):
    report_generator_name: str = Field(alias="ReportGeneratorName")
    """Name of the report generator."""

    type_: list[TypeOrStr] = Field(alias="Type")
    """Type of reports to generate. The following report types an be generated: License configuration report - Reports
    the number and details of consumed licenses for a license configuration. Resource report - Reports the tracked
    licenses and resource consumption for a license configuration."""

    report_context: ReportContext = Field(alias="ReportContext")
    report_frequency: ReportFrequency = Field(alias="ReportFrequency")
    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the report generator."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags to add to the report generator."""


class CreateLicenseManagerReportGeneratorRequestDict(TypedDict):
    report_generator_name: str
    type_: list[TypeOrStr]
    report_context: ReportContextDict
    report_frequency: ReportFrequencyDict
    client_token: str
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
