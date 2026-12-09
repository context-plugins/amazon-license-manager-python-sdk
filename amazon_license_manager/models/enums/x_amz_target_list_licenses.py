from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenses(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSES = "AWSLicenseManager.ListLicenses"

    __str__ = str.__str__


XAmzTargetListLicensesOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenses | str, open_enum_validator(XAmzTargetListLicenses)
]
