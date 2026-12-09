from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetExtendLicenseConsumption(str, Enum):
    AWS_LICENSE_MANAGER_EXTEND_LICENSE_CONSUMPTION = "AWSLicenseManager.ExtendLicenseConsumption"

    __str__ = str.__str__


XAmzTargetExtendLicenseConsumptionOrStr: TypeAlias = Annotated[
    XAmzTargetExtendLicenseConsumption | str, open_enum_validator(XAmzTargetExtendLicenseConsumption)
]
