from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeAwsLicenseManagerOperationsApi(str, Enum):
    """Type of server resource."""

    EC2_INSTANCE = "EC2_INSTANCE"
    EC2_HOST = "EC2_HOST"
    EC2_AMI = "EC2_AMI"
    RDS = "RDS"
    SYSTEMS_MANAGER_MANAGED_INSTANCE = "SYSTEMS_MANAGER_MANAGED_INSTANCE"

    __str__ = str.__str__


ResourceTypeAwsLicenseManagerOperationsApiOrStr: TypeAlias = Annotated[
    ResourceTypeAwsLicenseManagerOperationsApi | str, open_enum_validator(ResourceTypeAwsLicenseManagerOperationsApi)
]
