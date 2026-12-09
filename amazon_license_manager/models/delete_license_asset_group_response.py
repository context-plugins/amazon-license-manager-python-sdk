from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_aws_license_manager_license_asset_group_api import StatusAwsLicenseManagerLicenseAssetGroupApiOrStr


class DeleteLicenseAssetGroupResponse(SdkBaseModel):
    status: StatusAwsLicenseManagerLicenseAssetGroupApiOrStr = Field(alias="Status")
    """License asset group status."""


class DeleteLicenseAssetGroupResponseDict(TypedDict):
    status: StatusAwsLicenseManagerLicenseAssetGroupApiOrStr
