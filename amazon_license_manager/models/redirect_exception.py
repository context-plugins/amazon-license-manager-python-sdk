from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedirectException(SdkBaseModel):
    location: Optional[str] = Field(default=UNSET, alias="Location")
    message: Optional[str] = Field(default=UNSET, alias="Message")


class RedirectExceptionDict(TypedDict):
    location: NotRequired[str]
    message: NotRequired[str]
