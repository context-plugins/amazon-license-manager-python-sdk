from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLicenseConfiguration(str, Enum):
    AWS_LICENSE_MANAGER_DELETE_LICENSE_CONFIGURATION = "AWSLicenseManager.DeleteLicenseConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteLicenseConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLicenseConfiguration | str, open_enum_validator(XAmzTargetDeleteLicenseConfiguration)
]
