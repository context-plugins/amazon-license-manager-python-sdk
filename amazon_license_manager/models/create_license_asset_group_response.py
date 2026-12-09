from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateLicenseAssetGroupResponse(SdkBaseModel):
    license_asset_group_arn: str = Field(alias="LicenseAssetGroupArn")
    """Amazon Resource Name (ARN) of the license asset group."""

    status: str = Field(alias="Status")
    """License asset group status."""


class CreateLicenseAssetGroupResponseDict(TypedDict):
    license_asset_group_arn: str
    status: str
