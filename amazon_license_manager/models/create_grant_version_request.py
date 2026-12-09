from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_operation import AllowedOperationOrStr
from .enums.status import StatusOrStr
from .options import Options, OptionsDict


class CreateGrantVersionRequest(SdkBaseModel):
    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    grant_arn: str = Field(alias="GrantArn")
    """Amazon Resource Name (ARN) of the grant."""

    grant_name: Optional[str] = Field(default=UNSET, alias="GrantName")
    """Grant name."""

    allowed_operations: Optional[list[AllowedOperationOrStr]] = Field(default=UNSET, alias="AllowedOperations")
    """Allowed operations for the grant."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Grant status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Grant status reason."""

    source_version: Optional[str] = Field(default=UNSET, alias="SourceVersion")
    """Current version of the grant."""

    options: Optional[Options] = Field(default=UNSET, alias="Options")


class CreateGrantVersionRequestDict(TypedDict):
    client_token: str
    grant_arn: str
    grant_name: NotRequired[str]
    allowed_operations: NotRequired[list[AllowedOperationOrStr]]
    status: NotRequired[StatusOrStr]
    status_reason: NotRequired[str]
    source_version: NotRequired[str]
    options: NotRequired[OptionsDict]
