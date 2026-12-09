from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.resource_type_license_operation_failure import ResourceTypeLicenseOperationFailureOrStr
from .metadata import Metadata, MetadataDict


class LicenseOperationFailure(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """Amazon Resource Name (ARN) of the resource."""

    resource_type: Optional[ResourceTypeLicenseOperationFailureOrStr] = Field(default=UNSET, alias="ResourceType")
    """Resource type."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Error message."""

    failure_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FailureTime")
    """Failure time."""

    operation_name: Optional[str] = Field(default=UNSET, alias="OperationName")
    """Name of the operation."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """ID of the Amazon Web Services account that owns the resource."""

    operation_requested_by: Optional[str] = Field(default=UNSET, alias="OperationRequestedBy")
    """The requester is "License Manager Automated Discovery"."""

    metadata_list: Optional[list[Metadata]] = Field(default=UNSET, alias="MetadataList")
    """Reserved."""


class LicenseOperationFailureDict(TypedDict):
    resource_arn: NotRequired[str]
    resource_type: NotRequired[ResourceTypeLicenseOperationFailureOrStr]
    error_message: NotRequired[str]
    failure_time: NotRequired[RFC3339DateTime]
    operation_name: NotRequired[str]
    resource_owner_id: NotRequired[str]
    operation_requested_by: NotRequired[str]
    metadata_list: NotRequired[list[MetadataDict]]
