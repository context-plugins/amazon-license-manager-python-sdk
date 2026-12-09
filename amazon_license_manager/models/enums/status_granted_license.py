from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGrantedLicense(str, Enum):
    """Granted license status."""

    AVAILABLE = "AVAILABLE"
    PENDING_AVAILABLE = "PENDING_AVAILABLE"
    DEACTIVATED = "DEACTIVATED"
    SUSPENDED = "SUSPENDED"
    EXPIRED = "EXPIRED"
    PENDING_DELETE = "PENDING_DELETE"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusGrantedLicenseOrStr: TypeAlias = Annotated[StatusGrantedLicense | str, open_enum_validator(StatusGrantedLicense)]
