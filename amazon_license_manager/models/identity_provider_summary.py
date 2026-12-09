from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict
from .settings import Settings, SettingsDict


class IdentityProviderSummary(SdkBaseModel):
    identity_provider: IdentityProvider = Field(alias="IdentityProvider")
    """Exactly one member is set."""

    settings: Settings = Field(alias="Settings")
    product: str = Field(alias="Product")
    """The name of the user-based subscription product."""

    status: str = Field(alias="Status")
    """The status of the identity provider."""

    identity_provider_arn: Optional[str] = Field(default=UNSET, alias="IdentityProviderArn")
    """The Amazon Resource Name (ARN) of the identity provider."""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """The failure message associated with an identity provider."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The AWS Account ID of the owner of this resource."""


class IdentityProviderSummaryDict(TypedDict):
    identity_provider: IdentityProviderDict
    settings: SettingsDict
    product: str
    status: str
    identity_provider_arn: NotRequired[str]
    failure_message: NotRequired[str]
    owner_account_id: NotRequired[str]
