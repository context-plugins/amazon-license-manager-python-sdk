from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BorrowConfiguration(SdkBaseModel):
    allow_early_check_in: bool = Field(alias="AllowEarlyCheckIn")
    """Indicates whether early check-ins are allowed."""

    max_time_to_live_in_minutes: int = Field(alias="MaxTimeToLiveInMinutes")
    """Maximum time for the borrow configuration, in minutes."""


class BorrowConfigurationDict(TypedDict):
    allow_early_check_in: bool
    max_time_to_live_in_minutes: int
