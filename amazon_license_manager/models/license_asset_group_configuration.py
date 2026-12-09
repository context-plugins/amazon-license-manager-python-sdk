from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseAssetGroupConfiguration(SdkBaseModel):
    usage_dimension: Optional[str] = Field(default=UNSET, alias="UsageDimension")
    """License Asset Group Configuration Usage dimension."""


class LicenseAssetGroupConfigurationDict(TypedDict):
    usage_dimension: NotRequired[str]
