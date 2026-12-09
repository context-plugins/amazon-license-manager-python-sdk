from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAssetsForLicenseAssetGroup(str, Enum):
    AWS_LICENSE_MANAGER_LIST_ASSETS_FOR_LICENSE_ASSET_GROUP = "AWSLicenseManager.ListAssetsForLicenseAssetGroup"

    __str__ = str.__str__


XAmzTargetListAssetsForLicenseAssetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetListAssetsForLicenseAssetGroup | str, open_enum_validator(XAmzTargetListAssetsForLicenseAssetGroup)
]
