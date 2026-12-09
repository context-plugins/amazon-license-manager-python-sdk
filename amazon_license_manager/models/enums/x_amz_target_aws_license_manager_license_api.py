from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsLicenseManagerLicenseApi(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_LICENSE = "AWSLicenseManager.CreateLicense"

    __str__ = str.__str__


XAmzTargetAwsLicenseManagerLicenseApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsLicenseManagerLicenseApi | str, open_enum_validator(XAmzTargetAwsLicenseManagerLicenseApi)
]
