from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseCountingType(str, Enum):
    """Dimension used to track the license inventory."""

    V_CPU = "vCPU"
    INSTANCE = "Instance"
    CORE = "Core"
    SOCKET = "Socket"

    __str__ = str.__str__


LicenseCountingTypeOrStr: TypeAlias = Annotated[LicenseCountingType | str, open_enum_validator(LicenseCountingType)]
