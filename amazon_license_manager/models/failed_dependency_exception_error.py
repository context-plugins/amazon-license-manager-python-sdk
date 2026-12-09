from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedDependencyExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")


class FailedDependencyExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    error_code: NotRequired[str]
