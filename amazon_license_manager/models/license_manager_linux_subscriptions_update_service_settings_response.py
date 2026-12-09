from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .linux_subscriptions_discovery_settings import (
    LinuxSubscriptionsDiscoverySettings,
    LinuxSubscriptionsDiscoverySettingsDict,
)


class LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponse(SdkBaseModel):
    linux_subscriptions_discovery: Optional[str] = Field(default=UNSET, alias="LinuxSubscriptionsDiscovery")
    """Lists if discovery has been enabled for Linux subscriptions."""

    linux_subscriptions_discovery_settings: Optional[LinuxSubscriptionsDiscoverySettings] = Field(
        default=UNSET, alias="LinuxSubscriptionsDiscoverySettings"
    )
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Indicates the status of Linux subscriptions settings being applied."""

    status_message: Optional[dict[str, str]] = Field(default=UNSET, alias="StatusMessage")
    """A message which details the Linux subscriptions service settings current status."""

    home_regions: Optional[list[str]] = Field(default=UNSET, alias="HomeRegions")
    """The Region in which License Manager displays the aggregated data for Linux subscriptions."""


class LicenseManagerLinuxSubscriptionsUpdateServiceSettingsResponseDict(TypedDict):
    linux_subscriptions_discovery: NotRequired[str]
    linux_subscriptions_discovery_settings: NotRequired[LinuxSubscriptionsDiscoverySettingsDict]
    status: NotRequired[str]
    status_message: NotRequired[dict[str, str]]
    home_regions: NotRequired[list[str]]
