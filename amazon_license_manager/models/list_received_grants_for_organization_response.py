from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grant import Grant, GrantDict


class ListReceivedGrantsForOrganizationResponse(SdkBaseModel):
    grants: Optional[list[Grant]] = Field(default=UNSET, alias="Grants")
    """Lists the grants the organization has received."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListReceivedGrantsForOrganizationResponseDict(TypedDict):
    grants: NotRequired[list[GrantDict]]
    next_token: NotRequired[str]
