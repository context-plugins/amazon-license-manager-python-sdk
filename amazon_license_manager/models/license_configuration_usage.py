from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_variant_usikms import ResourceTypeVariantUsikmsOrStr


class LicenseConfigurationUsage(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource."""

    resource_type: Optional[ResourceTypeVariantUsikmsOrStr] = Field(default=UNSET, alias="ResourceType")
    """Type of resource."""

    resource_status: Optional[str] = Field(default=UNSET, alias="ResourceStatus")
    """Status of the resource."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """ID of the account that owns the resource."""

    association_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AssociationTime")
    """Time when the license configuration was initially associated with the resource."""

    consumed_licenses: Optional[int] = Field(default=UNSET, alias="ConsumedLicenses")
    """Number of licenses consumed by the resource."""


class LicenseConfigurationUsageDict(TypedDict):
    resource_arn: NotRequired[str]
    resource_type: NotRequired[ResourceTypeVariantUsikmsOrStr]
    resource_status: NotRequired[str]
    resource_owner_id: NotRequired[str]
    association_time: NotRequired[RFC3339DateTime]
    consumed_licenses: NotRequired[int]
