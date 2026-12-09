from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListResourceInventory(str, Enum):
    AWS_LICENSE_MANAGER_LIST_RESOURCE_INVENTORY = "AWSLicenseManager.ListResourceInventory"

    __str__ = str.__str__


XAmzTargetListResourceInventoryOrStr: TypeAlias = Annotated[
    XAmzTargetListResourceInventory | str, open_enum_validator(XAmzTargetListResourceInventory)
]
