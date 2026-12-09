from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsLicenseManagerLicenseConversionTaskApi(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_LICENSE_CONVERSION_TASK_FOR_RESOURCE = "AWSLicenseManager.CreateLicenseConversionTaskForResource"

    __str__ = str.__str__


XAmzTargetAwsLicenseManagerLicenseConversionTaskApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsLicenseManagerLicenseConversionTaskApi | str,
    open_enum_validator(XAmzTargetAwsLicenseManagerLicenseConversionTaskApi),
]
