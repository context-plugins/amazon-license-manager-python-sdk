from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenseVersions(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSE_VERSIONS = "AWSLicenseManager.ListLicenseVersions"

    __str__ = str.__str__


XAmzTargetListLicenseVersionsOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenseVersions | str, open_enum_validator(XAmzTargetListLicenseVersions)
]
