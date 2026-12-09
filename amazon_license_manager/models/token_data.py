from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TokenData(SdkBaseModel):
    token_id: Optional[str] = Field(default=UNSET, alias="TokenId")
    """Token ID."""

    token_type: Optional[str] = Field(default=UNSET, alias="TokenType")
    """Type of token generated. The supported value is REFRESH_TOKEN."""

    license_arn: Optional[str] = Field(default=UNSET, alias="LicenseArn")
    """Amazon Resource Name (ARN) of the license."""

    expiration_time: Optional[str] = Field(default=UNSET, alias="ExpirationTime")
    """Token expiration time, in ISO8601-UTC format."""

    token_properties: Optional[list[str]] = Field(default=UNSET, alias="TokenProperties")
    """Data specified by the caller."""

    role_arns: Optional[list[str]] = Field(default=UNSET, alias="RoleArns")
    """Amazon Resource Names (ARN) of the roles included in the token."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Token status. The possible values are AVAILABLE and DELETED."""


class TokenDataDict(TypedDict):
    token_id: NotRequired[str]
    token_type: NotRequired[str]
    license_arn: NotRequired[str]
    expiration_time: NotRequired[str]
    token_properties: NotRequired[list[str]]
    role_arns: NotRequired[list[str]]
    status: NotRequired[str]
