from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReceivedStatus(str, Enum):
    """Received status."""

    PENDING_WORKFLOW = "PENDING_WORKFLOW"
    PENDING_ACCEPT = "PENDING_ACCEPT"
    REJECTED = "REJECTED"
    ACTIVE = "ACTIVE"
    FAILED_WORKFLOW = "FAILED_WORKFLOW"
    DELETED = "DELETED"
    DISABLED = "DISABLED"
    WORKFLOW_COMPLETED = "WORKFLOW_COMPLETED"

    __str__ = str.__str__


ReceivedStatusOrStr: TypeAlias = Annotated[ReceivedStatus | str, open_enum_validator(ReceivedStatus)]
