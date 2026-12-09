from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLicenseAssetGroup(str, Enum):
    AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_GROUP = "AWSLicenseManager.DeleteLicenseAssetGroup"

    __str__ = str.__str__


XAmzTargetDeleteLicenseAssetGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLicenseAssetGroup | str, open_enum_validator(XAmzTargetDeleteLicenseAssetGroup)
]
