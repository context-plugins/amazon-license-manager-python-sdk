from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLicenseManagerReportGenerator(str, Enum):
    AWS_LICENSE_MANAGER_GET_LICENSE_MANAGER_REPORT_GENERATOR = "AWSLicenseManager.GetLicenseManagerReportGenerator"

    __str__ = str.__str__


XAmzTargetGetLicenseManagerReportGeneratorOrStr: TypeAlias = Annotated[
    XAmzTargetGetLicenseManagerReportGenerator | str, open_enum_validator(XAmzTargetGetLicenseManagerReportGenerator)
]
