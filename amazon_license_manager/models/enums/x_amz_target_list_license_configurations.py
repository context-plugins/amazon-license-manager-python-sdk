from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenseConfigurations(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS = "AWSLicenseManager.ListLicenseConfigurations"

    __str__ = str.__str__


XAmzTargetListLicenseConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenseConfigurations | str, open_enum_validator(XAmzTargetListLicenseConfigurations)
]
