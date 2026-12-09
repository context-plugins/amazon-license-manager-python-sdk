from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .active_directory_identity_provider import ActiveDirectoryIdentityProvider, ActiveDirectoryIdentityProviderDict


class IdentityProvider(SdkBaseModel):
    """Exactly one member is set."""

    active_directory_identity_provider: Optional[ActiveDirectoryIdentityProvider] = Field(
        default=UNSET, alias="ActiveDirectoryIdentityProvider"
    )


class IdentityProviderDict(TypedDict):
    active_directory_identity_provider: NotRequired[ActiveDirectoryIdentityProviderDict]
