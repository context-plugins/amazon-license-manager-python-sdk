from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DatetimeRange(SdkBaseModel):
    begin: str = Field(alias="Begin")
    """Start of the time range."""

    end: Optional[str] = Field(default=UNSET, alias="End")
    """End of the time range."""


class DatetimeRangeDict(TypedDict):
    begin: str
    end: NotRequired[str]
