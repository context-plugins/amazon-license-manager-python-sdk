from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class ListLinuxSubscriptionInstancesResponse(SdkBaseModel):
    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """An array that contains instance objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListLinuxSubscriptionInstancesResponseDict(TypedDict):
    instances: NotRequired[list[InstanceDict]]
    next_token: NotRequired[str]
