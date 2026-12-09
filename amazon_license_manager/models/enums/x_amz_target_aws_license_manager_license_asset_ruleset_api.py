from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsLicenseManagerLicenseAssetRulesetApi(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_LICENSE_ASSET_RULESET = "AWSLicenseManager.CreateLicenseAssetRuleset"

    __str__ = str.__str__


XAmzTargetAwsLicenseManagerLicenseAssetRulesetApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsLicenseManagerLicenseAssetRulesetApi | str,
    open_enum_validator(XAmzTargetAwsLicenseManagerLicenseAssetRulesetApi),
]
