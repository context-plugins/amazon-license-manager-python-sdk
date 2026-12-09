from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGrantVersion(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_GRANT_VERSION = "AWSLicenseManager.CreateGrantVersion"

    __str__ = str.__str__


XAmzTargetCreateGrantVersionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGrantVersion | str, open_enum_validator(XAmzTargetCreateGrantVersion)
]
