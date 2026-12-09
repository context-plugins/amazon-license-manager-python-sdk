from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict
from .settings import Settings, SettingsDict


class IdentityProviderRegisterIdentityProviderRequest(SdkBaseModel):
    identity_provider: IdentityProvider = Field(alias="IdentityProvider")
    """Exactly one member is set."""

    product: str = Field(alias="Product")
    """The name of the user-based subscription product. Valid values: VISUAL_STUDIO_ENTERPRISE |
    VISUAL_STUDIO_PROFESSIONAL | OFFICE_PROFESSIONAL_PLUS | OFFICE_STANDARD | REMOTE_DESKTOP_SERVICES"""

    settings: Optional[Settings] = Field(default=UNSET, alias="Settings")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags that apply to the identity provider's registration."""


class IdentityProviderRegisterIdentityProviderRequestDict(TypedDict):
    identity_provider: IdentityProviderDict
    product: str
    settings: NotRequired[SettingsDict]
    tags: NotRequired[dict[str, str]]
