from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApi(str, Enum):
    AWS_LICENSE_MANAGER_CREATE_LICENSE_MANAGER_REPORT_GENERATOR = "AWSLicenseManager.CreateLicenseManagerReportGenerator"

    __str__ = str.__str__


XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApi | str,
    open_enum_validator(XAmzTargetAwsLicenseManagerLicenseManagerReportGeneratorApi),
]
