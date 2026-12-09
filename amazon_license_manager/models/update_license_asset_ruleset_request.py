from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_asset_rule import LicenseAssetRule, LicenseAssetRuleDict


class UpdateLicenseAssetRulesetRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """License asset ruleset name."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """License asset ruleset description."""

    rules: list[LicenseAssetRule] = Field(alias="Rules")
    """License asset rules."""

    license_asset_ruleset_arn: str = Field(alias="LicenseAssetRulesetArn")
    """Amazon Resource Name (ARN) of the license asset ruleset."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class UpdateLicenseAssetRulesetRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    rules: list[LicenseAssetRuleDict]
    license_asset_ruleset_arn: str
    client_token: str
