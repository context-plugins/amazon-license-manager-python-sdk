from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict


class IdentityProviderDeregisterIdentityProviderRequest(SdkBaseModel):
    identity_provider: Optional[IdentityProvider] = Field(default=UNSET, alias="IdentityProvider")
    """Exactly one member is set."""

    product: Optional[str] = Field(default=UNSET, alias="Product")
    """The name of the user-based subscription product. Valid values: VISUAL_STUDIO_ENTERPRISE |
    VISUAL_STUDIO_PROFESSIONAL | OFFICE_PROFESSIONAL_PLUS | OFFICE_STANDARD | REMOTE_DESKTOP_SERVICES"""

    identity_provider_arn: Optional[str] = Field(default=UNSET, alias="IdentityProviderArn")
    """The Amazon Resource Name (ARN) that identifies the identity provider to deregister."""


class IdentityProviderDeregisterIdentityProviderRequestDict(TypedDict):
    identity_provider: NotRequired[IdentityProviderDict]
    product: NotRequired[str]
    identity_provider_arn: NotRequired[str]
