from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.report_type import ReportTypeOrStr
from .report_context import ReportContext, ReportContextDict
from .report_frequency import ReportFrequency, ReportFrequencyDict
from .s3_location import S3Location, S3LocationDict
from .tag_model import TagModel, TagModelDict


class ReportGenerator(SdkBaseModel):
    report_generator_name: Optional[str] = Field(default=UNSET, alias="ReportGeneratorName")
    """Name of the report generator."""

    report_type: Optional[list[ReportTypeOrStr]] = Field(default=UNSET, alias="ReportType")
    """Type of reports that are generated."""

    report_context: Optional[ReportContext] = Field(default=UNSET, alias="ReportContext")
    report_frequency: Optional[ReportFrequency] = Field(default=UNSET, alias="ReportFrequency")
    license_manager_report_generator_arn: Optional[str] = Field(default=UNSET, alias="LicenseManagerReportGeneratorArn")
    """Amazon Resource Name (ARN) of the report generator."""

    last_run_status: Optional[str] = Field(default=UNSET, alias="LastRunStatus")
    """Status of the last report generation attempt."""

    last_run_failure_reason: Optional[str] = Field(default=UNSET, alias="LastRunFailureReason")
    """Failure message for the last report generation attempt."""

    last_report_generation_time: Optional[str] = Field(default=UNSET, alias="LastReportGenerationTime")
    """Time the last report was generated at."""

    report_creator_account: Optional[str] = Field(default=UNSET, alias="ReportCreatorAccount")
    """The Amazon Web Services account ID used to create the report generator."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Description of the report generator."""

    s3_location: Optional[S3Location] = Field(default=UNSET, alias="S3Location")
    create_time: Optional[str] = Field(default=UNSET, alias="CreateTime")
    """Time the report was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags associated with the report generator."""


class ReportGeneratorDict(TypedDict):
    report_generator_name: NotRequired[str]
    report_type: NotRequired[list[ReportTypeOrStr]]
    report_context: NotRequired[ReportContextDict]
    report_frequency: NotRequired[ReportFrequencyDict]
    license_manager_report_generator_arn: NotRequired[str]
    last_run_status: NotRequired[str]
    last_run_failure_reason: NotRequired[str]
    last_report_generation_time: NotRequired[str]
    report_creator_account: NotRequired[str]
    description: NotRequired[str]
    s3_location: NotRequired[S3LocationDict]
    create_time: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
