from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_managed_resource_summary import ResourceTypeManagedResourceSummaryOrStr


class ManagedResourceSummary(SdkBaseModel):
    resource_type: Optional[ResourceTypeManagedResourceSummaryOrStr] = Field(default=UNSET, alias="ResourceType")
    """Type of resource associated with a license."""

    association_count: Optional[int] = Field(default=UNSET, alias="AssociationCount")
    """Number of resources associated with licenses."""


class ManagedResourceSummaryDict(TypedDict):
    resource_type: NotRequired[ResourceTypeManagedResourceSummaryOrStr]
    association_count: NotRequired[int]
