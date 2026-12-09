from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenseConfigurationsForOrganization(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSE_CONFIGURATIONS_FOR_ORGANIZATION = "AWSLicenseManager.ListLicenseConfigurationsForOrganization"

    __str__ = str.__str__


XAmzTargetListLicenseConfigurationsForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenseConfigurationsForOrganization | str,
    open_enum_validator(XAmzTargetListLicenseConfigurationsForOrganization),
]
