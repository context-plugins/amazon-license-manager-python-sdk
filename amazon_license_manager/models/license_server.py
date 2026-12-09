from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseServer(SdkBaseModel):
    provisioning_status: Optional[str] = Field(default=UNSET, alias="ProvisioningStatus")
    """The current state of the provisioning process for the RDS license server."""

    health_status: Optional[str] = Field(default=UNSET, alias="HealthStatus")
    """The health status of the RDS license server."""

    ipv4_address: Optional[str] = Field(default=UNSET, alias="Ipv4Address")
    """A list of domain IPv4 addresses that are used for the RDS license server."""

    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """A list of domain IPv6 addresses that are used for the RDS license server."""


class LicenseServerDict(TypedDict):
    provisioning_status: NotRequired[str]
    health_status: NotRequired[str]
    ipv4_address: NotRequired[str]
    ipv6_address: NotRequired[str]
