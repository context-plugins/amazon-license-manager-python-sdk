from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedDependencyException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")


class FailedDependencyExceptionDict(TypedDict):
    message: NotRequired[str]
    error_code: NotRequired[str]
