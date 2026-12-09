from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsLicenseManagerLicenseAssetGroupApi(str, Enum):
    """License asset group status."""

    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusAwsLicenseManagerLicenseAssetGroupApiOrStr: TypeAlias = Annotated[
    StatusAwsLicenseManagerLicenseAssetGroupApi | str, open_enum_validator(StatusAwsLicenseManagerLicenseAssetGroupApi)
]
