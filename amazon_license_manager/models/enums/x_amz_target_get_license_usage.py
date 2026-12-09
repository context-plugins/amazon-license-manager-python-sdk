from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLicenseUsage(str, Enum):
    AWS_LICENSE_MANAGER_GET_LICENSE_USAGE = "AWSLicenseManager.GetLicenseUsage"

    __str__ = str.__str__


XAmzTargetGetLicenseUsageOrStr: TypeAlias = Annotated[
    XAmzTargetGetLicenseUsage | str, open_enum_validator(XAmzTargetGetLicenseUsage)
]
