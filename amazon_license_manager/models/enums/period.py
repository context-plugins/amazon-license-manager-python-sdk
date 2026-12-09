from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Period(str, Enum):
    """Time period between each report. The period can be daily, weekly, or monthly."""

    DAY = "DAY"
    WEEK = "WEEK"
    MONTH = "MONTH"
    ONE_TIME = "ONE_TIME"

    __str__ = str.__str__


PeriodOrStr: TypeAlias = Annotated[Period | str, open_enum_validator(Period)]
