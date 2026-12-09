from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseUsageExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class LicenseUsageExceptionErrorDict(TypedDict):
    message: NotRequired[str]
