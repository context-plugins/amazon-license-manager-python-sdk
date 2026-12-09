from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLicenseServerEndpointResponse(SdkBaseModel):
    identity_provider_arn: Optional[str] = Field(default=UNSET, alias="IdentityProviderArn")
    """The Amazon Resource Name (ARN) of the identity provider specified in the request."""

    license_server_endpoint_arn: Optional[str] = Field(default=UNSET, alias="LicenseServerEndpointArn")
    """The ARN of the LicenseServerEndpoint resource."""


class CreateLicenseServerEndpointResponseDict(TypedDict):
    identity_provider_arn: NotRequired[str]
    license_server_endpoint_arn: NotRequired[str]
