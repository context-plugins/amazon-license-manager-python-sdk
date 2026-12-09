from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLicenseConversionTaskForResourceResponse(SdkBaseModel):
    license_conversion_task_id: Optional[str] = Field(default=UNSET, alias="LicenseConversionTaskId")
    """The ID of the created license type conversion task."""


class CreateLicenseConversionTaskForResourceResponseDict(TypedDict):
    license_conversion_task_id: NotRequired[str]
