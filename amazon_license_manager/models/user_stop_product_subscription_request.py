from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict


class UserStopProductSubscriptionRequest(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user name from the identity provider for the user."""

    identity_provider: Optional[IdentityProvider] = Field(default=UNSET, alias="IdentityProvider")
    """Exactly one member is set."""

    product: Optional[str] = Field(default=UNSET, alias="Product")
    """The name of the user-based subscription product. Valid values: VISUAL_STUDIO_ENTERPRISE |
    VISUAL_STUDIO_PROFESSIONAL | OFFICE_PROFESSIONAL_PLUS | OFFICE_STANDARD | REMOTE_DESKTOP_SERVICES"""

    product_user_arn: Optional[str] = Field(default=UNSET, alias="ProductUserArn")
    """The Amazon Resource Name (ARN) of the product user."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain name of the Active Directory that contains the user for whom to stop the product subscription."""


class UserStopProductSubscriptionRequestDict(TypedDict):
    username: NotRequired[str]
    identity_provider: NotRequired[IdentityProviderDict]
    product: NotRequired[str]
    product_user_arn: NotRequired[str]
    domain: NotRequired[str]
