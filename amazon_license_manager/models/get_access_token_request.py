from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAccessTokenRequest(SdkBaseModel):
    token: str = Field(alias="Token")
    """Refresh token, encoded as a JWT token."""

    token_properties: Optional[list[str]] = Field(default=UNSET, alias="TokenProperties")
    """Token properties to validate against those present in the JWT token."""


class GetAccessTokenRequestDict(TypedDict):
    token: str
    token_properties: NotRequired[list[str]]
