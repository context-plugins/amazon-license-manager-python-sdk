from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_license_conversion_task import StatusLicenseConversionTaskOrStr
from .license_conversion_context import LicenseConversionContext, LicenseConversionContextDict


class LicenseConversionTask(SdkBaseModel):
    license_conversion_task_id: Optional[str] = Field(default=UNSET, alias="LicenseConversionTaskId")
    """The ID of the license type conversion task."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource associated with the license type conversion task."""

    source_license_context: Optional[LicenseConversionContext] = Field(default=UNSET, alias="SourceLicenseContext")
    destination_license_context: Optional[LicenseConversionContext] = Field(
        default=UNSET, alias="DestinationLicenseContext"
    )
    status: Optional[StatusLicenseConversionTaskOrStr] = Field(default=UNSET, alias="Status")
    """The status of the conversion task."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message for the conversion task."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time the conversion task was started at."""

    license_conversion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LicenseConversionTime")
    """The time the usage operation value of the resource was changed."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time the conversion task was completed."""


class LicenseConversionTaskDict(TypedDict):
    license_conversion_task_id: NotRequired[str]
    resource_arn: NotRequired[str]
    source_license_context: NotRequired[LicenseConversionContextDict]
    destination_license_context: NotRequired[LicenseConversionContextDict]
    status: NotRequired[StatusLicenseConversionTaskOrStr]
    status_message: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    license_conversion_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
