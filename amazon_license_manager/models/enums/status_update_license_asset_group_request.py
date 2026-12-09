from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateLicenseAssetGroupRequest(str, Enum):
    """License asset group status. The possible values are ACTIVE | DISABLED."""

    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusUpdateLicenseAssetGroupRequestOrStr: TypeAlias = Annotated[
    StatusUpdateLicenseAssetGroupRequest | str, open_enum_validator(StatusUpdateLicenseAssetGroupRequest)
]
