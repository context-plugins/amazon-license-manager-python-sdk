from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .server_settings import ServerSettings, ServerSettingsDict


class LicenseServerSettings(SdkBaseModel):
    server_type: str = Field(alias="ServerType")
    """The type of license server."""

    server_settings: ServerSettings = Field(alias="ServerSettings")
    """Exactly one member is set."""


class LicenseServerSettingsDict(TypedDict):
    server_type: str
    server_settings: ServerSettingsDict
