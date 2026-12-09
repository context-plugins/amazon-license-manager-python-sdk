from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateLicenseManagerReportGenerator(str, Enum):
    AWS_LICENSE_MANAGER_UPDATE_LICENSE_MANAGER_REPORT_GENERATOR = "AWSLicenseManager.UpdateLicenseManagerReportGenerator"

    __str__ = str.__str__


XAmzTargetUpdateLicenseManagerReportGeneratorOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateLicenseManagerReportGenerator | str,
    open_enum_validator(XAmzTargetUpdateLicenseManagerReportGenerator),
]
