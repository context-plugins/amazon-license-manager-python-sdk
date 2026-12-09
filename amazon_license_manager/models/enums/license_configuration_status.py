from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseConfigurationStatus(str, Enum):
    """New status of the license configuration."""

    AVAILABLE = "AVAILABLE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LicenseConfigurationStatusOrStr: TypeAlias = Annotated[
    LicenseConfigurationStatus | str, open_enum_validator(LicenseConfigurationStatus)
]
