from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_variant_usikms import ResourceTypeVariantUsikmsOrStr


class ResourceInventory(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """ID of the resource."""

    resource_type: Optional[ResourceTypeVariantUsikmsOrStr] = Field(default=UNSET, alias="ResourceType")
    """Type of resource."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """Platform of the resource."""

    platform_version: Optional[str] = Field(default=UNSET, alias="PlatformVersion")
    """Platform version of the resource in the inventory."""

    resource_owning_account_id: Optional[str] = Field(default=UNSET, alias="ResourceOwningAccountId")
    """ID of the account that owns the resource."""

    marketplace_product_codes: Optional[list[str]] = Field(default=UNSET, alias="MarketplaceProductCodes")
    """List of Marketplace product codes associated with the resource."""

    usage_operation: Optional[str] = Field(default=UNSET, alias="UsageOperation")
    """Usage operation value that corresponds to the license type for billing purposes."""

    ami_id: Optional[str] = Field(default=UNSET, alias="AmiId")
    """Amazon Machine Image (AMI) ID associated with the resource."""

    host_id: Optional[str] = Field(default=UNSET, alias="HostId")
    """Dedicated Host ID where the resource is running."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """Region where the resource is located."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """EC2 instance type of the resource."""


class ResourceInventoryDict(TypedDict):
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeVariantUsikmsOrStr]
    resource_arn: NotRequired[str]
    platform: NotRequired[str]
    platform_version: NotRequired[str]
    resource_owning_account_id: NotRequired[str]
    marketplace_product_codes: NotRequired[list[str]]
    usage_operation: NotRequired[str]
    ami_id: NotRequired[str]
    host_id: NotRequired[str]
    region: NotRequired[str]
    instance_type: NotRequired[str]
