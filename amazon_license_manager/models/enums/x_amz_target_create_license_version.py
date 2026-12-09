from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateLicenseVersion(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_LICENSE_VERSION = "AWSLicenseManager.CreateLicenseVersion"

    __str__ = str.__str__


XAmzTargetCreateLicenseVersionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateLicenseVersion | str, open_enum_validator(XAmzTargetCreateLicenseVersion)
]
