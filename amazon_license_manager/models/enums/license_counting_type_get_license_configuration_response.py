from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LicenseCountingTypeGetLicenseConfigurationResponse(str, Enum):
    """Dimension for which the licenses are counted."""

    V_CPU = "vCPU"
    INSTANCE = "Instance"
    CORE = "Core"
    SOCKET = "Socket"

    __str__ = str.__str__


LicenseCountingTypeGetLicenseConfigurationResponseOrStr: TypeAlias = Annotated[
    LicenseCountingTypeGetLicenseConfigurationResponse | str,
    open_enum_validator(LicenseCountingTypeGetLicenseConfigurationResponse),
]
