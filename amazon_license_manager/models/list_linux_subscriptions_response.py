from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription import Subscription, SubscriptionDict


class ListLinuxSubscriptionsResponse(SdkBaseModel):
    subscriptions: Optional[list[Subscription]] = Field(default=UNSET, alias="Subscriptions")
    """An array that contains subscription objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListLinuxSubscriptionsResponseDict(TypedDict):
    subscriptions: NotRequired[list[SubscriptionDict]]
    next_token: NotRequired[str]
