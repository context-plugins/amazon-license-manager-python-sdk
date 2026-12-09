from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRejectGrant(str, Enum):
    AWS_LICENSE_MANAGER_REJECT_GRANT = "AWSLicenseManager.RejectGrant"

    __str__ = str.__str__


XAmzTargetRejectGrantOrStr: TypeAlias = Annotated[
    XAmzTargetRejectGrant | str, open_enum_validator(XAmzTargetRejectGrant)
]
