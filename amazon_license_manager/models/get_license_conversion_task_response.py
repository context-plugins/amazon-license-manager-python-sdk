from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_license_manager_license_conversion_task_api import (
    StatusAwsLicenseManagerLicenseConversionTaskApiOrStr,
)
from .license_conversion_context import LicenseConversionContext, LicenseConversionContextDict


class GetLicenseConversionTaskResponse(SdkBaseModel):
    license_conversion_task_id: Optional[str] = Field(default=UNSET, alias="LicenseConversionTaskId")
    """ID of the license type conversion task."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Names (ARN) of the resources the license conversion task is associated with."""

    source_license_context: Optional[LicenseConversionContext] = Field(default=UNSET, alias="SourceLicenseContext")
    destination_license_context: Optional[LicenseConversionContext] = Field(
        default=UNSET, alias="DestinationLicenseContext"
    )
    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message for the conversion task."""

    status: Optional[StatusAwsLicenseManagerLicenseConversionTaskApiOrStr] = Field(default=UNSET, alias="Status")
    """Status of the license type conversion task."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Time at which the license type conversion task was started ."""

    license_conversion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LicenseConversionTime")
    """Amount of time to complete the license type conversion."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Time at which the license type conversion task was completed."""


class GetLicenseConversionTaskResponseDict(TypedDict):
    license_conversion_task_id: NotRequired[str]
    resource_arn: NotRequired[str]
    source_license_context: NotRequired[LicenseConversionContextDict]
    destination_license_context: NotRequired[LicenseConversionContextDict]
    status_message: NotRequired[str]
    status: NotRequired[StatusAwsLicenseManagerLicenseConversionTaskApiOrStr]
    start_time: NotRequired[RFC3339DateTime]
    license_conversion_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
