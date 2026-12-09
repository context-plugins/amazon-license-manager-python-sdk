from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_conversion_task import LicenseConversionTask, LicenseConversionTaskDict


class ListLicenseConversionTasksResponse(SdkBaseModel):
    license_conversion_tasks: Optional[list[LicenseConversionTask]] = Field(
        default=UNSET, alias="LicenseConversionTasks"
    )
    """Information about the license configuration tasks for your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseConversionTasksResponseDict(TypedDict):
    license_conversion_tasks: NotRequired[list[LicenseConversionTaskDict]]
    next_token: NotRequired[str]
