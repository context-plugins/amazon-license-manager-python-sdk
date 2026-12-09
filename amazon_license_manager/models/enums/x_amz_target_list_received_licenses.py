from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListReceivedLicenses(str, Enum):
    AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES = "AWSLicenseManager.ListReceivedLicenses"

    __str__ = str.__str__


XAmzTargetListReceivedLicensesOrStr: TypeAlias = Annotated[
    XAmzTargetListReceivedLicenses | str, open_enum_validator(XAmzTargetListReceivedLicenses)
]
