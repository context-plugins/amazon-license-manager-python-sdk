from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_manager_linux_subscriptions_filter import (
    LicenseManagerLinuxSubscriptionsFilter,
    LicenseManagerLinuxSubscriptionsFilterDict,
)


class SubscriptionListLinuxSubscriptionInstancesRequest(SdkBaseModel):
    filters: Optional[list[LicenseManagerLinuxSubscriptionsFilter]] = Field(default=UNSET, alias="Filters")
    """An array of structures that you can use to filter the results by your specified criteria. For example, you can
    specify Region in the Name, with the contains operator to list all subscriptions that match a partial string in the
    Value, such as us-west. For each filter, you can specify one of the following values for the Name key to streamline
    results: AccountID AmiID DualSubscription InstanceID InstanceType ProductCode Region Status UsageOperation For each
    filter, you can use one of the following Operator values to define the behavior of the filter: contains equals
    Notequal"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum items to return in a request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to specify where to start paginating. This is the nextToken from a previously truncated response."""


class SubscriptionListLinuxSubscriptionInstancesRequestDict(TypedDict):
    filters: NotRequired[list[LicenseManagerLinuxSubscriptionsFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
