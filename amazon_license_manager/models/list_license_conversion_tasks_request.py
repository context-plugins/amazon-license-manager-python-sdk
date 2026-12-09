from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListLicenseConversionTasksRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters to scope the results. Valid filters are ResourceArns and Status."""


class ListLicenseConversionTasksRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
