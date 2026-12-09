from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cross_account_discovery_service_status import (
    CrossAccountDiscoveryServiceStatus,
    CrossAccountDiscoveryServiceStatusDict,
)
from .cross_region_discovery_status import CrossRegionDiscoveryStatus, CrossRegionDiscoveryStatusDict


class ServiceStatus(SdkBaseModel):
    cross_account_discovery: Optional[CrossAccountDiscoveryServiceStatus] = Field(
        default=UNSET, alias="CrossAccountDiscovery"
    )
    cross_region_discovery: Optional[CrossRegionDiscoveryStatus] = Field(default=UNSET, alias="CrossRegionDiscovery")


class ServiceStatusDict(TypedDict):
    cross_account_discovery: NotRequired[CrossAccountDiscoveryServiceStatusDict]
    cross_region_discovery: NotRequired[CrossRegionDiscoveryStatusDict]
