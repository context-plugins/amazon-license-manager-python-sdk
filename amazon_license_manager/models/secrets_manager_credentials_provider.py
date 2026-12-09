from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecretsManagerCredentialsProvider(SdkBaseModel):
    secret_id: Optional[str] = Field(default=UNSET, alias="SecretId")
    """The ID of the Secrets Manager secret that contains credentials."""


class SecretsManagerCredentialsProviderDict(TypedDict):
    secret_id: NotRequired[str]
