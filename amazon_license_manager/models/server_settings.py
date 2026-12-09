from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rds_sal_settings import RdsSalSettings, RdsSalSettingsDict


class ServerSettings(SdkBaseModel):
    """Exactly one member is set."""

    rds_sal_settings: Optional[RdsSalSettings] = Field(default=UNSET, alias="RdsSalSettings")


class ServerSettingsDict(TypedDict):
    rds_sal_settings: NotRequired[RdsSalSettingsDict]
