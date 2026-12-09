from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubscriptionGetRegisteredSubscriptionProviderRequest(SdkBaseModel):
    subscription_provider_arn: str = Field(alias="SubscriptionProviderArn")
    """The Amazon Resource Name (ARN) of the BYOL registration resource to get details for."""


class SubscriptionGetRegisteredSubscriptionProviderRequestDict(TypedDict):
    subscription_provider_arn: str
