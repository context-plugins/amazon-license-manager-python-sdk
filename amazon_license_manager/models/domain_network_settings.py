from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainNetworkSettings(SdkBaseModel):
    subnets: list[str] = Field(alias="Subnets")
    """Contains a list of subnets that apply for the Active Directory domain."""


class DomainNetworkSettingsDict(TypedDict):
    subnets: list[str]
