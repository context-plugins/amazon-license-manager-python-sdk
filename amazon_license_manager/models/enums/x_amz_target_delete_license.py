from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLicense(str, Enum):
    AWS_LICENSE_MANAGER_DELETE_LICENSE = "AWSLicenseManager.DeleteLicense"

    __str__ = str.__str__


XAmzTargetDeleteLicenseOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLicense | str, open_enum_validator(XAmzTargetDeleteLicense)
]
