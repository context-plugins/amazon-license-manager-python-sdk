from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLicenseAssetGroup(str, Enum):
    AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_GROUP = "AWSLicenseManager.UpdateLicenseAssetGroup"

    __str__ = str.__str__


XAmzTargetUpdateLicenseAssetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLicenseAssetGroup | str, open_enum_validator(XAmzTargetUpdateLicenseAssetGroup)
]
