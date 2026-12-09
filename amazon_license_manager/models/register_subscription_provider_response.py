from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterSubscriptionProviderResponse(SdkBaseModel):
    subscription_provider_source: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderSource")
    """The Linux subscription provider that you registered."""

    subscription_provider_arn: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderArn")
    """The Amazon Resource Name (ARN) of the Linux subscription provider resource that you registered."""

    subscription_provider_status: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderStatus")
    """Indicates the status of the registration action for the Linux subscription provider that you requested."""


class RegisterSubscriptionProviderResponseDict(TypedDict):
    subscription_provider_source: NotRequired[str]
    subscription_provider_arn: NotRequired[str]
    subscription_provider_status: NotRequired[str]
