from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .token_data import TokenData, TokenDataDict


class ListTokensResponse(SdkBaseModel):
    tokens: Optional[list[TokenData]] = Field(default=UNSET, alias="Tokens")
    """Received token details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListTokensResponseDict(TypedDict):
    tokens: NotRequired[list[TokenDataDict]]
    next_token: NotRequired[str]
