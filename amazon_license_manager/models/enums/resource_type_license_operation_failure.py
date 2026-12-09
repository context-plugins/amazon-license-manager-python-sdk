from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeLicenseOperationFailure(str, Enum):
    """Resource type."""

    EC2_INSTANCE = "EC2_INSTANCE"
    EC2_HOST = "EC2_HOST"
    EC2_AMI = "EC2_AMI"
    RDS = "RDS"
    SYSTEMS_MANAGER_MANAGED_INSTANCE = "SYSTEMS_MANAGER_MANAGED_INSTANCE"

    __str__ = str.__str__


ResourceTypeLicenseOperationFailureOrStr: TypeAlias = Annotated[
    ResourceTypeLicenseOperationFailure | str, open_enum_validator(ResourceTypeLicenseOperationFailure)
]
