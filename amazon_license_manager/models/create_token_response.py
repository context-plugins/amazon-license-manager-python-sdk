from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.token_type import TokenTypeOrStr


class CreateTokenResponse(SdkBaseModel):
    token_id: Optional[str] = Field(default=UNSET, alias="TokenId")
    """Token ID."""

    token_type: Optional[TokenTypeOrStr] = Field(default=UNSET, alias="TokenType")
    """Token type."""

    token: Optional[str] = Field(default=UNSET, alias="Token")
    """Refresh token, encoded as a JWT token."""


class CreateTokenResponseDict(TypedDict):
    token_id: NotRequired[str]
    token_type: NotRequired[TokenTypeOrStr]
    token: NotRequired[str]
