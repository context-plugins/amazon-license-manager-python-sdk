from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_manager_user_subscriptions_filter import (
    LicenseManagerUserSubscriptionsFilter,
    LicenseManagerUserSubscriptionsFilterDict,
)


class InstanceListInstancesRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return from a single request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to specify where to start paginating. This is the nextToken from a previously truncated response."""

    filters: Optional[list[LicenseManagerUserSubscriptionsFilter]] = Field(default=UNSET, alias="Filters")
    """You can use the following filters to streamline results: Status InstanceId"""


class InstanceListInstancesRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[LicenseManagerUserSubscriptionsFilterDict]]
