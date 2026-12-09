from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTokenRequest(SdkBaseModel):
    license_arn: str = Field(alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license. The ARN is mapped to the aud claim of the JWT token."""

    role_arns: Optional[list[str]] = Field(default=UNSET, alias="RoleArns")
    """Amazon Resource Name (ARN) of the IAM roles to embed in the token. License Manager does not check whether the
    roles are in use."""

    expiration_in_days: Optional[int] = Field(default=UNSET, alias="ExpirationInDays")
    """Token expiration, in days, counted from token creation. The default is 365 days."""

    token_properties: Optional[list[str]] = Field(default=UNSET, alias="TokenProperties")
    """Data specified by the caller to be included in the JWT token. The data is mapped to the amr claim of the JWT
    token."""

    client_token: str = Field(alias="ClientToken")
    """Idempotency token, valid for 10 minutes."""


class CreateTokenRequestDict(TypedDict):
    license_arn: str
    role_arns: NotRequired[list[str]]
    expiration_in_days: NotRequired[int]
    token_properties: NotRequired[list[str]]
    client_token: str
