from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLicense(str, Enum):
    AWS_LICENSE_MANAGER_GET_LICENSE = "AWSLicenseManager.GetLicense"

    __str__ = str.__str__


XAmzTargetGetLicenseOrStr: TypeAlias = Annotated[XAmzTargetGetLicense | str, open_enum_validator(XAmzTargetGetLicense)]
