from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantStatus(str, Enum):
    """Grant status."""

    PENDING_WORKFLOW = "PENDING_WORKFLOW"
    PENDING_ACCEPT = "PENDING_ACCEPT"
    REJECTED = "REJECTED"
    ACTIVE = "ACTIVE"
    FAILED_WORKFLOW = "FAILED_WORKFLOW"
    DELETED = "DELETED"
    PENDING_DELETE = "PENDING_DELETE"
    DISABLED = "DISABLED"
    WORKFLOW_COMPLETED = "WORKFLOW_COMPLETED"

    __str__ = str.__str__


GrantStatusOrStr: TypeAlias = Annotated[GrantStatus | str, open_enum_validator(GrantStatus)]
