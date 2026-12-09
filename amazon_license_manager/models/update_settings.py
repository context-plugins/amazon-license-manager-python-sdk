from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateSettings(SdkBaseModel):
    add_subnets: list[str] = Field(alias="AddSubnets")
    """The ID of one or more subnets in which License Manager will create a VPC endpoint for products that require
    connectivity to activation servers."""

    remove_subnets: list[str] = Field(alias="RemoveSubnets")
    """The ID of one or more subnets to remove."""

    security_group_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupId")
    """A security group ID that allows inbound TCP port 1688 communication between resources in your VPC and the VPC
    endpoints for activation servers."""


class UpdateSettingsDict(TypedDict):
    add_subnets: list[str]
    remove_subnets: list[str]
    security_group_id: NotRequired[str]
