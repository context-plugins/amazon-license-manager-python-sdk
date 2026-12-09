from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict


class InstanceSummary(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The ID of the EC2 instance, which provides user-based subscriptions."""

    status: str = Field(alias="Status")
    """The status of an EC2 instance resource."""

    products: list[str] = Field(alias="Products")
    """A list of provided user-based subscription products."""

    last_status_check_date: Optional[str] = Field(default=UNSET, alias="LastStatusCheckDate")
    """The date of the last status check."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message for an EC2 instance."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The AWS Account ID of the owner of this resource."""

    identity_provider: Optional[IdentityProvider] = Field(default=UNSET, alias="IdentityProvider")
    """Exactly one member is set."""


class InstanceSummaryDict(TypedDict):
    instance_id: str
    status: str
    products: list[str]
    last_status_check_date: NotRequired[str]
    status_message: NotRequired[str]
    owner_account_id: NotRequired[str]
    identity_provider: NotRequired[IdentityProviderDict]
