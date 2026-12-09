from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_asset_rule import LicenseAssetRule, LicenseAssetRuleDict
from .tag_model import TagModel, TagModelDict


class CreateLicenseAssetRulesetRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """License asset ruleset name."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """License asset ruleset description."""

    rules: list[LicenseAssetRule] = Field(alias="Rules")
    """License asset rules."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags to add to the license asset ruleset."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class CreateLicenseAssetRulesetRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    rules: list[LicenseAssetRuleDict]
    tags: NotRequired[list[TagModelDict]]
    client_token: str
