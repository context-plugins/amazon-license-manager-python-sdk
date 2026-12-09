from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListTokensRequest(SdkBaseModel):
    token_ids: Optional[list[str]] = Field(default=UNSET, alias="TokenIds")
    """Token IDs."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters to scope the results. The following filter is supported: LicenseArns"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""


class ListTokensRequestDict(TypedDict):
    token_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
