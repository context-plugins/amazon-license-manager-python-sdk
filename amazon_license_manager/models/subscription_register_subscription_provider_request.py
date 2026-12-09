from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscriptionRegisterSubscriptionProviderRequest(SdkBaseModel):
    subscription_provider_source: str = Field(alias="SubscriptionProviderSource")
    """The supported Linux subscription provider to register."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of the secret where you've stored your subscription provider's access token. For
    RHEL subscriptions managed through the Red Hat Subscription Manager (RHSM), the secret contains your Red Hat Offline
    token."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The metadata tags to assign to your registered Linux subscription provider resource."""


class SubscriptionRegisterSubscriptionProviderRequestDict(TypedDict):
    subscription_provider_source: str
    secret_arn: str
    tags: NotRequired[dict[str, str]]
