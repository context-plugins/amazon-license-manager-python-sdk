from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .linux_subscriptions_discovery_settings import (
    LinuxSubscriptionsDiscoverySettings,
    LinuxSubscriptionsDiscoverySettingsDict,
)


class SubscriptionUpdateServiceSettingsRequest(SdkBaseModel):
    linux_subscriptions_discovery: str = Field(alias="LinuxSubscriptionsDiscovery")
    """Describes if the discovery of Linux subscriptions is enabled."""

    linux_subscriptions_discovery_settings: LinuxSubscriptionsDiscoverySettings = Field(
        alias="LinuxSubscriptionsDiscoverySettings"
    )
    allow_update: Optional[bool] = Field(default=UNSET, alias="AllowUpdate")
    """Describes if updates are allowed to the service settings for Linux subscriptions. If you allow updates, you can
    aggregate Linux subscription data in more than one home Region."""


class SubscriptionUpdateServiceSettingsRequestDict(TypedDict):
    linux_subscriptions_discovery: str
    linux_subscriptions_discovery_settings: LinuxSubscriptionsDiscoverySettingsDict
    allow_update: NotRequired[bool]
