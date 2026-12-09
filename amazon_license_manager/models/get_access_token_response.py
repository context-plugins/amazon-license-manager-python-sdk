from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAccessTokenResponse(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="AccessToken")
    """Temporary access token."""


class GetAccessTokenResponseDict(TypedDict):
    access_token: NotRequired[str]
