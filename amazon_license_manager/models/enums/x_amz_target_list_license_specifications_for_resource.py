from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenseSpecificationsForResource(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSE_SPECIFICATIONS_FOR_RESOURCE = "AWSLicenseManager.ListLicenseSpecificationsForResource"

    __str__ = str.__str__


XAmzTargetListLicenseSpecificationsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenseSpecificationsForResource | str,
    open_enum_validator(XAmzTargetListLicenseSpecificationsForResource),
]
