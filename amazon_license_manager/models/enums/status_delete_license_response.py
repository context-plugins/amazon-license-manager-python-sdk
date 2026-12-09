from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteLicenseResponse(str, Enum):
    """License status."""

    PENDING_DELETE = "PENDING_DELETE"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusDeleteLicenseResponseOrStr: TypeAlias = Annotated[
    StatusDeleteLicenseResponse | str, open_enum_validator(StatusDeleteLicenseResponse)
]
