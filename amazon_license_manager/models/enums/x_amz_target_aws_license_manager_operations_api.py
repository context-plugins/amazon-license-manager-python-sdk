from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsLicenseManagerOperationsApi(str, Enum):
    AWS_LICENSE_MANAGER_CHECK_IN_LICENSE = "AWSLicenseManager.CheckInLicense"

    __str__ = str.__str__


XAmzTargetAwsLicenseManagerOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsLicenseManagerOperationsApi | str, open_enum_validator(XAmzTargetAwsLicenseManagerOperationsApi)
]
