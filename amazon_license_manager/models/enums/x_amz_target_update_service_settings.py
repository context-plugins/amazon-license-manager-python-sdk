from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateServiceSettings(str, Enum):
    AWS_LICENSE_MANAGER_UPDATE_SERVICE_SETTINGS = "AWSLicenseManager.UpdateServiceSettings"

    __str__ = str.__str__


XAmzTargetUpdateServiceSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateServiceSettings | str, open_enum_validator(XAmzTargetUpdateServiceSettings)
]
