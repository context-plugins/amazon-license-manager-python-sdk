from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LicenseServerDeleteLicenseServerEndpointRequest(SdkBaseModel):
    license_server_endpoint_arn: str = Field(alias="LicenseServerEndpointArn")
    """The Amazon Resource Name (ARN) that identifies the LicenseServerEndpoint resource to delete."""

    server_type: str = Field(alias="ServerType")
    """The type of License Server that the delete request refers to."""


class LicenseServerDeleteLicenseServerEndpointRequestDict(TypedDict):
    license_server_endpoint_arn: str
    server_type: str
