from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region_status import RegionStatus, RegionStatusDict


class CrossRegionDiscoveryStatus(SdkBaseModel):
    message: Optional[dict[str, RegionStatus]] = Field(default=UNSET, alias="Message")
    """Map of region status messages for cross-region discovery."""


class CrossRegionDiscoveryStatusDict(TypedDict):
    message: NotRequired[dict[str, RegionStatusDict]]
