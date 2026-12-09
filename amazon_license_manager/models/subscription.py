from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Subscription(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the subscription."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of subscription. The type can be subscription-included with Amazon EC2, Bring Your Own Subscription
    model (BYOS), or from the Amazon Web Services Marketplace. Certain subscriptions may use licensing from the Amazon
    Web Services Marketplace as well as OS licensing from Amazon EC2 or BYOS."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The total amount of running instances using this subscription."""


class SubscriptionDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    instance_count: NotRequired[int]
