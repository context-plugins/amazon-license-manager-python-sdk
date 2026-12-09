from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_user_summary import InstanceUserSummary, InstanceUserSummaryDict


class ListUserAssociationsResponse(SdkBaseModel):
    instance_user_summaries: Optional[list[InstanceUserSummary]] = Field(default=UNSET, alias="InstanceUserSummaries")
    """Metadata that describes the list user association operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListUserAssociationsResponseDict(TypedDict):
    instance_user_summaries: NotRequired[list[InstanceUserSummaryDict]]
    next_token: NotRequired[str]
