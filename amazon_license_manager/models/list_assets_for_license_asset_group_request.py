from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAssetsForLicenseAssetGroupRequest(SdkBaseModel):
    license_asset_group_arn: str = Field(alias="LicenseAssetGroupArn")
    """Amazon Resource Name (ARN) of the license asset group."""

    asset_type: str = Field(alias="AssetType")
    """Asset type. The possible values are Instance | License | LicenseConfiguration."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListAssetsForLicenseAssetGroupRequestDict(TypedDict):
    license_asset_group_arn: str
    asset_type: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
