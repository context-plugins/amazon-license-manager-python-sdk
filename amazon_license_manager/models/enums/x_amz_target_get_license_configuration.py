from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLicenseConfiguration(str, Enum):
    AWS_LICENSE_MANAGER_GET_LICENSE_CONFIGURATION = "AWSLicenseManager.GetLicenseConfiguration"

    __str__ = str.__str__


XAmzTargetGetLicenseConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetLicenseConfiguration | str, open_enum_validator(XAmzTargetGetLicenseConfiguration)
]
