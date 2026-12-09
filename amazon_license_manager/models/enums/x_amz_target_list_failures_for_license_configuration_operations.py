from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFailuresForLicenseConfigurationOperations(str, Enum):
    AWS_LICENSE_MANAGER_LIST_FAILURES_FOR_LICENSE_CONFIGURATION_OPERATIONS = "AWSLicenseManager.ListFailuresForLicenseConfigurationOperations"

    __str__ = str.__str__


XAmzTargetListFailuresForLicenseConfigurationOperationsOrStr: TypeAlias = Annotated[
    XAmzTargetListFailuresForLicenseConfigurationOperations | str,
    open_enum_validator(XAmzTargetListFailuresForLicenseConfigurationOperations),
]
