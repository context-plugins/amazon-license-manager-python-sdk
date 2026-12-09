from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLicenseSpecificationsForResource(str, Enum):
    AWS_LICENSE_MANAGER_UPDATE_LICENSE_SPECIFICATIONS_FOR_RESOURCE = "AWSLicenseManager.UpdateLicenseSpecificationsForResource"

    __str__ = str.__str__


XAmzTargetUpdateLicenseSpecificationsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLicenseSpecificationsForResource | str,
    open_enum_validator(XAmzTargetUpdateLicenseSpecificationsForResource),
]
