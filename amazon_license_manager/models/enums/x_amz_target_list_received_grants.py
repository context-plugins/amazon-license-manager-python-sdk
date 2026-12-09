from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListReceivedGrants(str, Enum):
    AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS = "AWSLicenseManager.ListReceivedGrants"

    __str__ = str.__str__


XAmzTargetListReceivedGrantsOrStr: TypeAlias = Annotated[
    XAmzTargetListReceivedGrants | str, open_enum_validator(XAmzTargetListReceivedGrants)
]
