from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUsageForLicenseConfiguration(str, Enum):
    AWS_LICENSE_MANAGER_LIST_USAGE_FOR_LICENSE_CONFIGURATION = "AWSLicenseManager.ListUsageForLicenseConfiguration"

    __str__ = str.__str__


XAmzTargetListUsageForLicenseConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetListUsageForLicenseConfiguration | str, open_enum_validator(XAmzTargetListUsageForLicenseConfiguration)
]
