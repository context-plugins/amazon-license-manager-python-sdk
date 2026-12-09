from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grant import Grant, GrantDict


class GetGrantResponse(SdkBaseModel):
    grant: Optional[Grant] = Field(default=UNSET, alias="Grant")


class GetGrantResponseDict(TypedDict):
    grant: NotRequired[GrantDict]
