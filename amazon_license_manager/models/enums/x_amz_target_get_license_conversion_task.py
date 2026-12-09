from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLicenseConversionTask(str, Enum):
    AWS_LICENSE_MANAGER_GET_LICENSE_CONVERSION_TASK = "AWSLicenseManager.GetLicenseConversionTask"

    __str__ = str.__str__


XAmzTargetGetLicenseConversionTaskOrStr: TypeAlias = Annotated[
    XAmzTargetGetLicenseConversionTask | str, open_enum_validator(XAmzTargetGetLicenseConversionTask)
]
