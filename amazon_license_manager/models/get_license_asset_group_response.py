from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .license_asset_group import LicenseAssetGroup, LicenseAssetGroupDict


class GetLicenseAssetGroupResponse(SdkBaseModel):
    license_asset_group: LicenseAssetGroup = Field(alias="LicenseAssetGroup")


class GetLicenseAssetGroupResponseDict(TypedDict):
    license_asset_group: LicenseAssetGroupDict
