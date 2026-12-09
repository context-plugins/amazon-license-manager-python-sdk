from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type import ResourceTypeOrStr


class ConsumedLicenseSummary(SdkBaseModel):
    resource_type: Optional[ResourceTypeOrStr] = Field(default=UNSET, alias="ResourceType")
    """Resource type of the resource consuming a license."""

    consumed_licenses: Optional[int] = Field(default=UNSET, alias="ConsumedLicenses")
    """Number of licenses consumed by the resource."""


class ConsumedLicenseSummaryDict(TypedDict):
    resource_type: NotRequired[ResourceTypeOrStr]
    consumed_licenses: NotRequired[int]
