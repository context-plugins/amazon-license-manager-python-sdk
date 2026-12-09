from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_server_endpoint import LicenseServerEndpoint, LicenseServerEndpointDict


class DeleteLicenseServerEndpointResponse(SdkBaseModel):
    license_server_endpoint: Optional[LicenseServerEndpoint] = Field(default=UNSET, alias="LicenseServerEndpoint")


class DeleteLicenseServerEndpointResponseDict(TypedDict):
    license_server_endpoint: NotRequired[LicenseServerEndpointDict]
