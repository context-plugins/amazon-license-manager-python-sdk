from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAssociationsForLicenseConfiguration(str, Enum):
    AWS_LICENSE_MANAGER_LIST_ASSOCIATIONS_FOR_LICENSE_CONFIGURATION = "AWSLicenseManager.ListAssociationsForLicenseConfiguration"

    __str__ = str.__str__


XAmzTargetListAssociationsForLicenseConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetListAssociationsForLicenseConfiguration | str,
    open_enum_validator(XAmzTargetListAssociationsForLicenseConfiguration),
]
