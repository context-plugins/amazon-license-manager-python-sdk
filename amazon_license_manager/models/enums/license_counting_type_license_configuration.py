from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseCountingTypeLicenseConfiguration(str, Enum):
    """Dimension to use to track the license inventory."""

    V_CPU = "vCPU"
    INSTANCE = "Instance"
    CORE = "Core"
    SOCKET = "Socket"

    __str__ = str.__str__


LicenseCountingTypeLicenseConfigurationOrStr: TypeAlias = Annotated[
    LicenseCountingTypeLicenseConfiguration | str, open_enum_validator(LicenseCountingTypeLicenseConfiguration)
]
