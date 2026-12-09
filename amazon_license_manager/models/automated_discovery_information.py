from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AutomatedDiscoveryInformation(SdkBaseModel):
    last_run_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastRunTime")
    """Time that automated discovery last ran."""


class AutomatedDiscoveryInformationDict(TypedDict):
    last_run_time: NotRequired[RFC3339DateTime]
