from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_operation import AllowedOperationOrStr
from .enums.grant_type_received_metadata import GrantTypeReceivedMetadataOrStr
from .enums.received_status import ReceivedStatusOrStr


class ReceivedMetadata(SdkBaseModel):
    received_status: Optional[ReceivedStatusOrStr] = Field(default=UNSET, alias="ReceivedStatus")
    """Received status."""

    received_status_reason: Optional[str] = Field(default=UNSET, alias="ReceivedStatusReason")
    """Received status reason."""

    allowed_operations: Optional[list[AllowedOperationOrStr]] = Field(default=UNSET, alias="AllowedOperations")
    """Allowed operations."""

    grant_type: Optional[GrantTypeReceivedMetadataOrStr] = Field(default=UNSET, alias="GrantType")
    """The type of the grant through which the license was received. Valid values: BuyerGrant - Grants you the
    entitlement to use the license. DelegateGrant - Gives you read-only visibility into the licenses and grants
    distributed to buyers, with no entitlement to use them."""


class ReceivedMetadataDict(TypedDict):
    received_status: NotRequired[ReceivedStatusOrStr]
    received_status_reason: NotRequired[str]
    allowed_operations: NotRequired[list[AllowedOperationOrStr]]
    grant_type: NotRequired[GrantTypeReceivedMetadataOrStr]
