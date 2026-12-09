from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_server_settings import LicenseServerSettings, LicenseServerSettingsDict


class LicenseServerCreateLicenseServerEndpointRequest(SdkBaseModel):
    identity_provider_arn: str = Field(alias="IdentityProviderArn")
    """The Amazon Resource Name (ARN) that identifies the IdentityProvider resource that contains details about a
    registered identity provider. In the case of Active Directory, that can be a self-managed Active Directory or an
    Amazon Web Services Managed Active Directory that contains user identity details."""

    license_server_settings: LicenseServerSettings = Field(alias="LicenseServerSettings")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags that apply for the license server endpoint."""


class LicenseServerCreateLicenseServerEndpointRequestDict(TypedDict):
    identity_provider_arn: str
    license_server_settings: LicenseServerSettingsDict
    tags: NotRequired[dict[str, str]]
