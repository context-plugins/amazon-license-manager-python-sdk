from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsLicenseManagerLicenseConversionTaskApi(str, Enum):
    """Status of the license type conversion task."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsLicenseManagerLicenseConversionTaskApiOrStr: TypeAlias = Annotated[
    StatusAwsLicenseManagerLicenseConversionTaskApi | str,
    open_enum_validator(StatusAwsLicenseManagerLicenseConversionTaskApi),
]
