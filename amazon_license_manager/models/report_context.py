from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ReportContext(SdkBaseModel):
    license_configuration_arns: Optional[list[str]] = Field(default=UNSET, alias="licenseConfigurationArns")
    """Amazon Resource Name (ARN) of the license configuration that this generator reports on."""

    license_asset_group_arns: Optional[list[str]] = Field(default=UNSET, alias="licenseAssetGroupArns")
    """Amazon Resource Names (ARNs) of the license asset groups to include in the report."""

    report_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="reportStartDate")
    """Start date for the report data collection period."""

    report_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="reportEndDate")
    """End date for the report data collection period."""


class ReportContextDict(TypedDict):
    license_configuration_arns: NotRequired[list[str]]
    license_asset_group_arns: NotRequired[list[str]]
    report_start_date: NotRequired[RFC3339DateTime]
    report_end_date: NotRequired[RFC3339DateTime]
