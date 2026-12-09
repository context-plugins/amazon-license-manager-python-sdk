from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registered_subscription_provider import RegisteredSubscriptionProvider, RegisteredSubscriptionProviderDict


class ListRegisteredSubscriptionProvidersResponse(SdkBaseModel):
    registered_subscription_providers: Optional[list[RegisteredSubscriptionProvider]] = Field(
        default=UNSET, alias="RegisteredSubscriptionProviders"
    )
    """The list of BYOL registration resources that fit the criteria you specified in the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListRegisteredSubscriptionProvidersResponseDict(TypedDict):
    registered_subscription_providers: NotRequired[list[RegisteredSubscriptionProviderDict]]
    next_token: NotRequired[str]
