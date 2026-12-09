from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetServiceSettings(str, Enum):
    AWS_LICENSE_MANAGER_GET_SERVICE_SETTINGS = "AWSLicenseManager.GetServiceSettings"

    __str__ = str.__str__


XAmzTargetGetServiceSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetGetServiceSettings | str, open_enum_validator(XAmzTargetGetServiceSettings)
]
