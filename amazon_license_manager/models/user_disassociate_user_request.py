from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict


class UserDisassociateUserRequest(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name from the Active Directory identity provider for the user."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the EC2 instance which provides user-based subscriptions."""

    identity_provider: Optional[IdentityProvider] = Field(default=UNSET, alias="IdentityProvider")
    """Exactly one member is set."""

    instance_user_arn: Optional[str] = Field(default=UNSET, alias="InstanceUserArn")
    """The Amazon Resource Name (ARN) of the user to disassociate from the EC2 instance."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain name of the Active Directory that contains information for the user to disassociate."""


class UserDisassociateUserRequestDict(TypedDict):
    username: NotRequired[str]
    instance_id: NotRequired[str]
    identity_provider: NotRequired[IdentityProviderDict]
    instance_user_arn: NotRequired[str]
    domain: NotRequired[str]
