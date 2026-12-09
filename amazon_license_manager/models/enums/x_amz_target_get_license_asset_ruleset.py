from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLicenseAssetRuleset(str, Enum):
    AWS_LICENSE_MANAGER_GET_LICENSE_ASSET_RULESET = "AWSLicenseManager.GetLicenseAssetRuleset"

    __str__ = str.__str__


XAmzTargetGetLicenseAssetRulesetOrStr: TypeAlias = Annotated[
    XAmzTargetGetLicenseAssetRuleset | str, open_enum_validator(XAmzTargetGetLicenseAssetRuleset)
]
