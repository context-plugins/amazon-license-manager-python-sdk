from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionStatus(SdkBaseModel):
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Status value for the region."""


class RegionStatusDict(TypedDict):
    status: NotRequired[str]
