from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProvisionalConfiguration(SdkBaseModel):
    max_time_to_live_in_minutes: int = Field(alias="MaxTimeToLiveInMinutes")
    """Maximum time for the provisional configuration, in minutes."""


class ProvisionalConfigurationDict(TypedDict):
    max_time_to_live_in_minutes: int
