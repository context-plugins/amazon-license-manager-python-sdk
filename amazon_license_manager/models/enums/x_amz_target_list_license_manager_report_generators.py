from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLicenseManagerReportGenerators(str, Enum):
    AWS_LICENSE_MANAGER_LIST_LICENSE_MANAGER_REPORT_GENERATORS = "AWSLicenseManager.ListLicenseManagerReportGenerators"

    __str__ = str.__str__


XAmzTargetListLicenseManagerReportGeneratorsOrStr: TypeAlias = Annotated[
    XAmzTargetListLicenseManagerReportGenerators | str,
    open_enum_validator(XAmzTargetListLicenseManagerReportGenerators),
]
