from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListLicenseAssetRulesetsRequest(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters to scope the results. Following filters are supported Name"""

    show_aws_managed_license_asset_rulesets: Optional[bool] = Field(
        default=UNSET, alias="ShowAWSManagedLicenseAssetRulesets"
    )
    """Specifies whether to show License Manager managed license asset rulesets."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseAssetRulesetsRequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    show_aws_managed_license_asset_rulesets: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
