from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secrets_manager_credentials_provider import (
    SecretsManagerCredentialsProvider,
    SecretsManagerCredentialsProviderDict,
)


class CredentialsProvider(SdkBaseModel):
    """Exactly one member is set."""

    secrets_manager_credentials_provider: Optional[SecretsManagerCredentialsProvider] = Field(
        default=UNSET, alias="SecretsManagerCredentialsProvider"
    )


class CredentialsProviderDict(TypedDict):
    secrets_manager_credentials_provider: NotRequired[SecretsManagerCredentialsProviderDict]
