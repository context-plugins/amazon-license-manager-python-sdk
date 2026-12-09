from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenseAssetGroups(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_GROUPS = "AWSLicenseManager.ListLicenseAssetGroups"

    __str__ = str.__str__


XAmzTargetListLicenseAssetGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenseAssetGroups | str, open_enum_validator(XAmzTargetListLicenseAssetGroups)
]
