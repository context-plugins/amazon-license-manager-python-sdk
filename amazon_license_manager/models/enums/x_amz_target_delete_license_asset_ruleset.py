from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLicenseAssetRuleset(str, Enum):
    AWS_LICENSE_MANAGER_DELETE_LICENSE_ASSET_RULESET = "AWSLicenseManager.DeleteLicenseAssetRuleset"

    __str__ = str.__str__


XAmzTargetDeleteLicenseAssetRulesetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLicenseAssetRuleset | str, open_enum_validator(XAmzTargetDeleteLicenseAssetRuleset)
]
