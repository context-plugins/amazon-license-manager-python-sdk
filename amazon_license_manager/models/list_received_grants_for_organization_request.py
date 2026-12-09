from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListReceivedGrantsForOrganizationRequest(SdkBaseModel):
    license_arn: str = Field(alias="LicenseArn")
    """The Amazon Resource Name (ARN) of the received license."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters to scope the results. The following filters are supported: ParentArn GranteePrincipalArn"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""


class ListReceivedGrantsForOrganizationRequestDict(TypedDict):
    license_arn: str
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
