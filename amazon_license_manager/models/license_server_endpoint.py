from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_server import LicenseServer, LicenseServerDict
from .server_endpoint import ServerEndpoint, ServerEndpointDict


class LicenseServerEndpoint(SdkBaseModel):
    identity_provider_arn: Optional[str] = Field(default=UNSET, alias="IdentityProviderArn")
    """The Amazon Resource Name (ARN) of the identity provider that's associated with the RDS license server
    endpoint."""

    server_type: Optional[str] = Field(default=UNSET, alias="ServerType")
    """The type of license server."""

    server_endpoint: Optional[ServerEndpoint] = Field(default=UNSET, alias="ServerEndpoint")
    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The message associated with the provisioning status, if there is one."""

    license_server_endpoint_id: Optional[str] = Field(default=UNSET, alias="LicenseServerEndpointId")
    """The ID of the license server endpoint."""

    license_server_endpoint_arn: Optional[str] = Field(default=UNSET, alias="LicenseServerEndpointArn")
    """The ARN of the ServerEndpoint resource for the RDS license server."""

    license_server_endpoint_provisioning_status: Optional[str] = Field(
        default=UNSET, alias="LicenseServerEndpointProvisioningStatus"
    )
    """The current state of the provisioning process for the RDS license server endpoint"""

    license_servers: Optional[list[LicenseServer]] = Field(default=UNSET, alias="LicenseServers")
    """An array of LicenseServer resources that represent the license servers that are accessed through this
    endpoint."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The timestamp when License Manager created the license server endpoint."""


class LicenseServerEndpointDict(TypedDict):
    identity_provider_arn: NotRequired[str]
    server_type: NotRequired[str]
    server_endpoint: NotRequired[ServerEndpointDict]
    status_message: NotRequired[str]
    license_server_endpoint_id: NotRequired[str]
    license_server_endpoint_arn: NotRequired[str]
    license_server_endpoint_provisioning_status: NotRequired[str]
    license_servers: NotRequired[list[LicenseServerDict]]
    creation_time: NotRequired[str]
