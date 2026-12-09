from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLicenseConversionTaskRequest(SdkBaseModel):
    license_conversion_task_id: str = Field(alias="LicenseConversionTaskId")
    """ID of the license type conversion task to retrieve information on."""


class GetLicenseConversionTaskRequestDict(TypedDict):
    license_conversion_task_id: str
