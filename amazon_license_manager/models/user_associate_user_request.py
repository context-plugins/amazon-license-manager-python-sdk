from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict


class UserAssociateUserRequest(SdkBaseModel):
    username: str = Field(alias="Username")
    """The user name from the identity provider."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the EC2 instance that provides the user-based subscription."""

    identity_provider: IdentityProvider = Field(alias="IdentityProvider")
    """Exactly one member is set."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain name of the Active Directory that contains information for the user to associate."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags that apply for the user association."""


class UserAssociateUserRequestDict(TypedDict):
    username: str
    instance_id: str
    identity_provider: IdentityProviderDict
    domain: NotRequired[str]
    tags: NotRequired[dict[str, str]]
