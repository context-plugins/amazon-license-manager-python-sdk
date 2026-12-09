from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListReceivedGrantsForOrganization(str, Enum):
    AWS_LICENSE_MANAGER_LIST_RECEIVED_GRANTS_FOR_ORGANIZATION = "AWSLicenseManager.ListReceivedGrantsForOrganization"

    __str__ = str.__str__


XAmzTargetListReceivedGrantsForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetListReceivedGrantsForOrganization | str, open_enum_validator(XAmzTargetListReceivedGrantsForOrganization)
]
