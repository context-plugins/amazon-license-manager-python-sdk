from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLicenseAssetGroupRequest(SdkBaseModel):
    license_asset_group_arn: str = Field(alias="LicenseAssetGroupArn")
    """Amazon Resource Name (ARN) of the license asset group."""


class DeleteLicenseAssetGroupRequestDict(TypedDict):
    license_asset_group_arn: str
