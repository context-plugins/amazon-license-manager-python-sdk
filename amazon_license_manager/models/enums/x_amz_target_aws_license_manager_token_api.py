from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsLicenseManagerTokenApi(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_TOKEN = "AWSLicenseManager.CreateToken"

    __str__ = str.__str__


XAmzTargetAwsLicenseManagerTokenApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsLicenseManagerTokenApi | str, open_enum_validator(XAmzTargetAwsLicenseManagerTokenApi)
]
