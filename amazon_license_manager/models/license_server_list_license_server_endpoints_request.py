from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_manager_user_subscriptions_filter import (
    LicenseManagerUserSubscriptionsFilter,
    LicenseManagerUserSubscriptionsFilterDict,
)


class LicenseServerListLicenseServerEndpointsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return from a single request."""

    filters: Optional[list[LicenseManagerUserSubscriptionsFilter]] = Field(default=UNSET, alias="Filters")
    """You can use the following filters to streamline results: IdentityProviderArn"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to specify where to start paginating. This is the nextToken from a previously truncated response."""


class LicenseServerListLicenseServerEndpointsRequestDict(TypedDict):
    max_results: NotRequired[int]
    filters: NotRequired[list[LicenseManagerUserSubscriptionsFilterDict]]
    next_token: NotRequired[str]
