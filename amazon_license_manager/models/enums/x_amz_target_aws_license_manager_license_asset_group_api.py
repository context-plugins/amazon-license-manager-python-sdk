from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsLicenseManagerLicenseAssetGroupApi(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_GROUP = "AWSLicenseManager.CreateLicenseAssetGroup"

    __str__ = str.__str__


XAmzTargetAwsLicenseManagerLicenseAssetGroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsLicenseManagerLicenseAssetGroupApi | str,
    open_enum_validator(XAmzTargetAwsLicenseManagerLicenseAssetGroupApi),
]
