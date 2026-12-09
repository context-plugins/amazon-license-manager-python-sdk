from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .report_generator import ReportGenerator, ReportGeneratorDict


class ListLicenseManagerReportGeneratorsResponse(SdkBaseModel):
    report_generators: Optional[list[ReportGenerator]] = Field(default=UNSET, alias="ReportGenerators")
    """A report generator that creates periodic reports about your license configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseManagerReportGeneratorsResponseDict(TypedDict):
    report_generators: NotRequired[list[ReportGeneratorDict]]
    next_token: NotRequired[str]
