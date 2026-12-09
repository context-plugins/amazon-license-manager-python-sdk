from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_asset_rule import LicenseAssetRule, LicenseAssetRuleDict


class LicenseAssetRuleset(SdkBaseModel):
    name: str = Field(alias="Name")
    """License asset ruleset name."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """License asset ruleset description."""

    rules: list[LicenseAssetRule] = Field(alias="Rules")
    """License asset rules."""

    license_asset_ruleset_arn: str = Field(alias="LicenseAssetRulesetArn")
    """Amazon Resource Name (ARN) of the license asset ruleset."""


class LicenseAssetRulesetDict(TypedDict):
    name: str
    description: NotRequired[str]
    rules: list[LicenseAssetRuleDict]
    license_asset_ruleset_arn: str
