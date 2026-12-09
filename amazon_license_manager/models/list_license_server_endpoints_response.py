from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_server_endpoint import LicenseServerEndpoint, LicenseServerEndpointDict


class ListLicenseServerEndpointsResponse(SdkBaseModel):
    license_server_endpoints: Optional[list[LicenseServerEndpoint]] = Field(
        default=UNSET, alias="LicenseServerEndpoints"
    )
    """An array of LicenseServerEndpoint resources that contain detailed information about the RDS License Servers that
    meet the request criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListLicenseServerEndpointsResponseDict(TypedDict):
    license_server_endpoints: NotRequired[list[LicenseServerEndpointDict]]
    next_token: NotRequired[str]
