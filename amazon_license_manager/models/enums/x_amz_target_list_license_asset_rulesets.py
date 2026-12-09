from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenseAssetRulesets(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSE_ASSET_RULESETS = "AWSLicenseManager.ListLicenseAssetRulesets"

    __str__ = str.__str__


XAmzTargetListLicenseAssetRulesetsOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenseAssetRulesets | str, open_enum_validator(XAmzTargetListLicenseAssetRulesets)
]
