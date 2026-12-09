from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeManagedResourceSummary(str, Enum):
    """Type of resource associated with a license."""

    EC2_INSTANCE = "EC2_INSTANCE"
    EC2_HOST = "EC2_HOST"
    EC2_AMI = "EC2_AMI"
    RDS = "RDS"
    SYSTEMS_MANAGER_MANAGED_INSTANCE = "SYSTEMS_MANAGER_MANAGED_INSTANCE"

    __str__ = str.__str__


ResourceTypeManagedResourceSummaryOrStr: TypeAlias = Annotated[
    ResourceTypeManagedResourceSummary | str, open_enum_validator(ResourceTypeManagedResourceSummary)
]
