from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsLicenseManagerLicenseConfigurationsApi(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_LICENSE_CONFIGURATION = "AWSLicenseManager.CreateLicenseConfiguration"

    __str__ = str.__str__


XAmzTargetAwsLicenseManagerLicenseConfigurationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsLicenseManagerLicenseConfigurationsApi | str,
    open_enum_validator(XAmzTargetAwsLicenseManagerLicenseConfigurationsApi),
]
