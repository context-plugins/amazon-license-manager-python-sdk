from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteGrant(str, Enum):
    AWS_LICENSE_MANAGER_DELETE_GRANT = "AWSLicenseManager.DeleteGrant"

    __str__ = str.__str__


XAmzTargetDeleteGrantOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteGrant | str, open_enum_validator(XAmzTargetDeleteGrant)
]
