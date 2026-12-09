from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict
from .license_manager_user_subscriptions_filter import (
    LicenseManagerUserSubscriptionsFilter,
    LicenseManagerUserSubscriptionsFilterDict,
)


class UserListUserAssociationsRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the EC2 instance, which provides user-based subscriptions."""

    identity_provider: IdentityProvider = Field(alias="IdentityProvider")
    """Exactly one member is set."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return from a single request."""

    filters: Optional[list[LicenseManagerUserSubscriptionsFilter]] = Field(default=UNSET, alias="Filters")
    """You can use the following filters to streamline results: Status Username Domain"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to specify where to start paginating. This is the nextToken from a previously truncated response."""


class UserListUserAssociationsRequestDict(TypedDict):
    instance_id: str
    identity_provider: IdentityProviderDict
    max_results: NotRequired[int]
    filters: NotRequired[list[LicenseManagerUserSubscriptionsFilterDict]]
    next_token: NotRequired[str]
