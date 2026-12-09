from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAccessToken(str, Enum):
    AWS_LICENSE_MANAGER_GET_ACCESS_TOKEN = "AWSLicenseManager.GetAccessToken"

    __str__ = str.__str__


XAmzTargetGetAccessTokenOrStr: TypeAlias = Annotated[
    XAmzTargetGetAccessToken | str, open_enum_validator(XAmzTargetGetAccessToken)
]
