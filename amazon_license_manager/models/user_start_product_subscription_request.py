from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict


class UserStartProductSubscriptionRequest(SdkBaseModel):
    username: str = Field(alias="Username")
    """The user name from the identity provider of the user."""

    identity_provider: IdentityProvider = Field(alias="IdentityProvider")
    """Exactly one member is set."""

    product: str = Field(alias="Product")
    """The name of the user-based subscription product. Valid values: VISUAL_STUDIO_ENTERPRISE |
    VISUAL_STUDIO_PROFESSIONAL | OFFICE_PROFESSIONAL_PLUS | OFFICE_STANDARD | REMOTE_DESKTOP_SERVICES"""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain name of the Active Directory that contains the user for whom to start the product subscription."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags that apply to the product subscription."""


class UserStartProductSubscriptionRequestDict(TypedDict):
    username: str
    identity_provider: IdentityProviderDict
    product: str
    domain: NotRequired[str]
    tags: NotRequired[dict[str, str]]
