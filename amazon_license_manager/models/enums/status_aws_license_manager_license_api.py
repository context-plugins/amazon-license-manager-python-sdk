from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsLicenseManagerLicenseApi(str, Enum):
    """License status."""

    AVAILABLE = "AVAILABLE"
    PENDING_AVAILABLE = "PENDING_AVAILABLE"
    DEACTIVATED = "DEACTIVATED"
    SUSPENDED = "SUSPENDED"
    EXPIRED = "EXPIRED"
    PENDING_DELETE = "PENDING_DELETE"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusAwsLicenseManagerLicenseApiOrStr: TypeAlias = Annotated[
    StatusAwsLicenseManagerLicenseApi | str, open_enum_validator(StatusAwsLicenseManagerLicenseApi)
]
