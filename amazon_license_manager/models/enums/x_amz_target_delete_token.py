from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteToken(str, Enum):
    AWS_LICENSE_MANAGER_DELETE_TOKEN = "AWSLicenseManager.DeleteToken"

    __str__ = str.__str__


XAmzTargetDeleteTokenOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteToken | str, open_enum_validator(XAmzTargetDeleteToken)
]
