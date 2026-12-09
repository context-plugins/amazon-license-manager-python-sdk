from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_summary import InstanceSummary, InstanceSummaryDict


class ListInstancesResponse(SdkBaseModel):
    instance_summaries: Optional[list[InstanceSummary]] = Field(default=UNSET, alias="InstanceSummaries")
    """An array of InstanceSummary resources that contain details about the instances that provide user-based
    subscriptions and also meet the request criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListInstancesResponseDict(TypedDict):
    instance_summaries: NotRequired[list[InstanceSummaryDict]]
    next_token: NotRequired[str]
