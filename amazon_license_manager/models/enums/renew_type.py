from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RenewType(str, Enum):
    """Renewal frequency."""

    NONE = "None"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"

    __str__ = str.__str__


RenewTypeOrStr: TypeAlias = Annotated[RenewType | str, open_enum_validator(RenewType)]
