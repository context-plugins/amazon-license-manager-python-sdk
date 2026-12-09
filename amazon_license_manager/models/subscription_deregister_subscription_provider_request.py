from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubscriptionDeregisterSubscriptionProviderRequest(SdkBaseModel):
    subscription_provider_arn: str = Field(alias="SubscriptionProviderArn")
    """The Amazon Resource Name (ARN) of the subscription provider resource to deregister."""


class SubscriptionDeregisterSubscriptionProviderRequestDict(TypedDict):
    subscription_provider_arn: str
