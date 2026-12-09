from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTokenRequest(SdkBaseModel):
    token_id: str = Field(alias="TokenId")
    """Token ID."""


class DeleteTokenRequestDict(TypedDict):
    token_id: str
