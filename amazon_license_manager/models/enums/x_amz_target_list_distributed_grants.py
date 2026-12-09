from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDistributedGrants(str, Enum):
    AWS_LICENSE_MANAGER_LIST_DISTRIBUTED_GRANTS = "AWSLicenseManager.ListDistributedGrants"

    __str__ = str.__str__


XAmzTargetListDistributedGrantsOrStr: TypeAlias = Annotated[
    XAmzTargetListDistributedGrants | str, open_enum_validator(XAmzTargetListDistributedGrants)
]
