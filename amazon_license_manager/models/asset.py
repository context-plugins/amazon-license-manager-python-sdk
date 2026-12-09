from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Asset(SdkBaseModel):
    asset_arn: Optional[str] = Field(default=UNSET, alias="AssetArn")
    """Amazon Resource Name (ARN) of the asset."""

    latest_asset_discovery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestAssetDiscoveryTime")
    """Latest asset discovery time."""


class AssetDict(TypedDict):
    asset_arn: NotRequired[str]
    latest_asset_discovery_time: NotRequired[RFC3339DateTime]
