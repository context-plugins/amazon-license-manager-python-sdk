from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_asset_ruleset import LicenseAssetRuleset, LicenseAssetRulesetDict


class ListLicenseAssetRulesetsResponse(SdkBaseModel):
    license_asset_rulesets: Optional[list[LicenseAssetRuleset]] = Field(default=UNSET, alias="LicenseAssetRulesets")
    """License asset rulesets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListLicenseAssetRulesetsResponseDict(TypedDict):
    license_asset_rulesets: NotRequired[list[LicenseAssetRulesetDict]]
    next_token: NotRequired[str]
