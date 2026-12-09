from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Settings(SdkBaseModel):
    subnets: list[str] = Field(alias="Subnets")
    """The subnets defined for the registered identity provider."""

    security_group_id: str = Field(alias="SecurityGroupId")
    """A security group ID that allows inbound TCP port 1688 communication between resources in your VPC and the VPC
    endpoint for activation servers."""


class SettingsDict(TypedDict):
    subnets: list[str]
    security_group_id: str
