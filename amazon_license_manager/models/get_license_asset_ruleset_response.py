from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .license_asset_ruleset import LicenseAssetRuleset, LicenseAssetRulesetDict


class GetLicenseAssetRulesetResponse(SdkBaseModel):
    license_asset_ruleset: LicenseAssetRuleset = Field(alias="LicenseAssetRuleset")


class GetLicenseAssetRulesetResponseDict(TypedDict):
    license_asset_ruleset: LicenseAssetRulesetDict
