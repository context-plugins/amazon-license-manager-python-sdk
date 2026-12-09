from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLicenseConversionTask(str, Enum):
    """The status of the conversion task."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusLicenseConversionTaskOrStr: TypeAlias = Annotated[
    StatusLicenseConversionTask | str, open_enum_validator(StatusLicenseConversionTask)
]
