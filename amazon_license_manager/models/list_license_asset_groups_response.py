from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_asset_group import LicenseAssetGroup, LicenseAssetGroupDict


class ListLicenseAssetGroupsResponse(SdkBaseModel):
    license_asset_groups: Optional[list[LicenseAssetGroup]] = Field(default=UNSET, alias="LicenseAssetGroups")
    """License asset groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseAssetGroupsResponseDict(TypedDict):
    license_asset_groups: NotRequired[list[LicenseAssetGroupDict]]
    next_token: NotRequired[str]
