from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGrant(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_GRANT = "AWSLicenseManager.CreateGrant"

    __str__ = str.__str__


XAmzTargetCreateGrantOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGrant | str, open_enum_validator(XAmzTargetCreateGrant)
]
