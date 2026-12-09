from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLicenseConfiguration(str, Enum):
    AWS_LICENSE_MANAGER_UPDATE_LICENSE_CONFIGURATION = "AWSLicenseManager.UpdateLicenseConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateLicenseConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLicenseConfiguration | str, open_enum_validator(XAmzTargetUpdateLicenseConfiguration)
]
