from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .credentials_provider import CredentialsProvider, CredentialsProviderDict


class RdsSalSettings(SdkBaseModel):
    rds_sal_credentials_provider: CredentialsProvider = Field(alias="RdsSalCredentialsProvider")
    """Exactly one member is set."""


class RdsSalSettingsDict(TypedDict):
    rds_sal_credentials_provider: CredentialsProviderDict
