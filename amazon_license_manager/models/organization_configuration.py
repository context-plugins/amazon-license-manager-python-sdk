from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OrganizationConfiguration(SdkBaseModel):
    enable_integration: bool = Field(alias="EnableIntegration")
    """Enables Organizations integration."""


class OrganizationConfigurationDict(TypedDict):
    enable_integration: bool
