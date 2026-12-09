from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LinuxSubscriptionsDiscoverySettings(SdkBaseModel):
    source_regions: list[str] = Field(alias="SourceRegions")
    """The Regions in which to discover data for Linux subscriptions."""

    organization_integration: str = Field(alias="OrganizationIntegration")
    """Details if you have enabled resource discovery across your accounts in Organizations."""


class LinuxSubscriptionsDiscoverySettingsDict(TypedDict):
    source_regions: list[str]
    organization_integration: str
