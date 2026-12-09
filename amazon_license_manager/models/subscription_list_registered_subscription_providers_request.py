from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubscriptionListRegisteredSubscriptionProvidersRequest(SdkBaseModel):
    subscription_provider_sources: Optional[list[str]] = Field(default=UNSET, alias="SubscriptionProviderSources")
    """To filter your results, specify which subscription providers to return in the list."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum items to return in a request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to specify where to start paginating. This is the nextToken from a previously truncated response."""


class SubscriptionListRegisteredSubscriptionProvidersRequestDict(TypedDict):
    subscription_provider_sources: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
