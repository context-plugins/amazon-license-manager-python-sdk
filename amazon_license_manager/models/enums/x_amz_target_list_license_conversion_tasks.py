from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenseConversionTasks(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSE_CONVERSION_TASKS = "AWSLicenseManager.ListLicenseConversionTasks"

    __str__ = str.__str__


XAmzTargetListLicenseConversionTasksOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenseConversionTasks | str, open_enum_validator(XAmzTargetListLicenseConversionTasks)
]
