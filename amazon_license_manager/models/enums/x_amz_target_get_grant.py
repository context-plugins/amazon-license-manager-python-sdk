from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetGrant(str, Enum):
    AWS_LICENSE_MANAGER_GET_GRANT = "AWSLicenseManager.GetGrant"

    __str__ = str.__str__


XAmzTargetGetGrantOrStr: TypeAlias = Annotated[XAmzTargetGetGrant | str, open_enum_validator(XAmzTargetGetGrant)]
