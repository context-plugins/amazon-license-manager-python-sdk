from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LicenseAssetGroupProperty(SdkBaseModel):
    key: str = Field(alias="Key")
    """Property key."""

    value: str = Field(alias="Value")
    """Property value."""


class LicenseAssetGroupPropertyDict(TypedDict):
    key: str
    value: str
