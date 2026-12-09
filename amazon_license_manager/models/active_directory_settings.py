from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credentials_provider import CredentialsProvider, CredentialsProviderDict
from .domain_network_settings import DomainNetworkSettings, DomainNetworkSettingsDict


class ActiveDirectorySettings(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The domain name for the Active Directory."""

    domain_ipv4_list: Optional[list[str]] = Field(default=UNSET, alias="DomainIpv4List")
    """A list of domain IPv4 addresses that are used for the Active Directory."""

    domain_ipv6_list: Optional[list[str]] = Field(default=UNSET, alias="DomainIpv6List")
    """A list of domain IPv6 addresses that are used for the Active Directory."""

    domain_credentials_provider: Optional[CredentialsProvider] = Field(default=UNSET, alias="DomainCredentialsProvider")
    """Exactly one member is set."""

    domain_network_settings: Optional[DomainNetworkSettings] = Field(default=UNSET, alias="DomainNetworkSettings")


class ActiveDirectorySettingsDict(TypedDict):
    domain_name: NotRequired[str]
    domain_ipv4_list: NotRequired[list[str]]
    domain_ipv6_list: NotRequired[list[str]]
    domain_credentials_provider: NotRequired[CredentialsProviderDict]
    domain_network_settings: NotRequired[DomainNetworkSettingsDict]
