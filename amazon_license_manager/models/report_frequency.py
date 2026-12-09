from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.period import PeriodOrStr


class ReportFrequency(SdkBaseModel):
    value: Optional[int] = UNSET
    """Number of times within the frequency period that a report is generated. The only supported value is 1."""

    period: Optional[PeriodOrStr] = UNSET
    """Time period between each report. The period can be daily, weekly, or monthly."""


class ReportFrequencyDict(TypedDict):
    value: NotRequired[int]
    period: NotRequired[PeriodOrStr]
