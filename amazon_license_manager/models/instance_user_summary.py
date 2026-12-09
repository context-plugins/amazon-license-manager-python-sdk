from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict


class InstanceUserSummary(SdkBaseModel):
    username: str = Field(alias="Username")
    """The user name from the identity provider for the user."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the EC2 instance that provides user-based subscriptions."""

    identity_provider: IdentityProvider = Field(alias="IdentityProvider")
    """Exactly one member is set."""

    status: str = Field(alias="Status")
    """The status of a user associated with an EC2 instance."""

    instance_user_arn: Optional[str] = Field(default=UNSET, alias="InstanceUserArn")
    """The Amazon Resource Name (ARN) that identifies the instance user."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message for users of an EC2 instance."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain name of the Active Directory that contains the user information for the product subscription."""

    association_date: Optional[str] = Field(default=UNSET, alias="AssociationDate")
    """The date a user was associated with an EC2 instance."""

    disassociation_date: Optional[str] = Field(default=UNSET, alias="DisassociationDate")
    """The date a user was disassociated from an EC2 instance."""


class InstanceUserSummaryDict(TypedDict):
    username: str
    instance_id: str
    identity_provider: IdentityProviderDict
    status: str
    instance_user_arn: NotRequired[str]
    status_message: NotRequired[str]
    domain: NotRequired[str]
    association_date: NotRequired[str]
    disassociation_date: NotRequired[str]
