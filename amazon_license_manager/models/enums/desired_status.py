from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DesiredStatus(str, Enum):
    """The status of the grant after License Manager creates it. The only supported value is ACTIVE. Specify ACTIVE to
    create and activate the grant in one request. You can specify this option only for the CreateGrant operation, and
    only when the grant principal is an organization or an organizational unit (OU). To change the status of an existing
    grant, use the Status parameter of the CreateGrantVersion operation."""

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


DesiredStatusOrStr: TypeAlias = Annotated[DesiredStatus | str, open_enum_validator(DesiredStatus)]
