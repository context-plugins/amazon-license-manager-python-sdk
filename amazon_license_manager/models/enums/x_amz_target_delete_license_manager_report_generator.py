from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteLicenseManagerReportGenerator(str, Enum):
    AWS_LICENSE_MANAGER_DELETE_LICENSE_MANAGER_REPORT_GENERATOR = "AWSLicenseManager.DeleteLicenseManagerReportGenerator"

    __str__ = str.__str__


XAmzTargetDeleteLicenseManagerReportGeneratorOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteLicenseManagerReportGenerator | str,
    open_enum_validator(XAmzTargetDeleteLicenseManagerReportGenerator),
]
