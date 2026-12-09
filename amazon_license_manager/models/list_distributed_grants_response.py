from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grant import Grant, GrantDict


class ListDistributedGrantsResponse(SdkBaseModel):
    grants: Optional[list[Grant]] = Field(default=UNSET, alias="Grants")
    """Distributed grant details."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListDistributedGrantsResponseDict(TypedDict):
    grants: NotRequired[list[GrantDict]]
    next_token: NotRequired[str]
