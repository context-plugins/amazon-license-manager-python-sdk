from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_manager_linux_subscriptions_filter import (
    LicenseManagerLinuxSubscriptionsFilter,
    LicenseManagerLinuxSubscriptionsFilterDict,
)


class SubscriptionListLinuxSubscriptionsRequest(SdkBaseModel):
    filters: Optional[list[LicenseManagerLinuxSubscriptionsFilter]] = Field(default=UNSET, alias="Filters")
    """An array of structures that you can use to filter the results to those that match one or more sets of key-value
    pairs that you specify. For example, you can filter by the name of Subscription with an optional operator to see
    subscriptions that match, partially match, or don't match a certain subscription's name. The valid names for this
    filter are: Subscription The valid Operators for this filter are: contains equals Notequal"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum items to return in a request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to specify where to start paginating. This is the nextToken from a previously truncated response."""


class SubscriptionListLinuxSubscriptionsRequestDict(TypedDict):
    filters: NotRequired[list[LicenseManagerLinuxSubscriptionsFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
