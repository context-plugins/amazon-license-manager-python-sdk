from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListReceivedLicensesForOrganization(str, Enum):
    AWS_LICENSE_MANAGER_LIST_RECEIVED_LICENSES_FOR_ORGANIZATION = "AWSLicenseManager.ListReceivedLicensesForOrganization"

    __str__ = str.__str__


XAmzTargetListReceivedLicensesForOrganizationOrStr: TypeAlias = Annotated[
    XAmzTargetListReceivedLicensesForOrganization | str,
    open_enum_validator(XAmzTargetListReceivedLicensesForOrganization),
]
