from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset import Asset, AssetDict


class ListAssetsForLicenseAssetGroupResponse(SdkBaseModel):
    assets: Optional[list[Asset]] = Field(default=UNSET, alias="Assets")
    """Assets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListAssetsForLicenseAssetGroupResponseDict(TypedDict):
    assets: NotRequired[list[AssetDict]]
    next_token: NotRequired[str]
