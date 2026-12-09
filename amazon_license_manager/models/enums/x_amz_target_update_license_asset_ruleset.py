from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLicenseAssetRuleset(str, Enum):
    AWS_LICENSE_MANAGER_UPDATE_LICENSE_ASSET_RULESET = "AWSLicenseManager.UpdateLicenseAssetRuleset"

    __str__ = str.__str__


XAmzTargetUpdateLicenseAssetRulesetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLicenseAssetRuleset | str, open_enum_validator(XAmzTargetUpdateLicenseAssetRuleset)
]
