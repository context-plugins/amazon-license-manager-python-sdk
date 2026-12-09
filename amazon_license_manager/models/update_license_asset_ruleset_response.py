from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateLicenseAssetRulesetResponse(SdkBaseModel):
    license_asset_ruleset_arn: str = Field(alias="LicenseAssetRulesetArn")
    """Amazon Resource Name (ARN) of the license asset ruleset."""


class UpdateLicenseAssetRulesetResponseDict(TypedDict):
    license_asset_ruleset_arn: str
