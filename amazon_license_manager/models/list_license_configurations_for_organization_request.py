from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListLicenseConfigurationsForOrganizationRequest(SdkBaseModel):
    license_configuration_arns: Optional[list[str]] = Field(default=UNSET, alias="LicenseConfigurationArns")
    """License configuration ARNs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters to scope the results."""


class ListLicenseConfigurationsForOrganizationRequestDict(TypedDict):
    license_configuration_arns: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
