from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license_operation_failure import LicenseOperationFailure, LicenseOperationFailureDict


class ListFailuresForLicenseConfigurationOperationsResponse(SdkBaseModel):
    license_operation_failure_list: Optional[list[LicenseOperationFailure]] = Field(
        default=UNSET, alias="LicenseOperationFailureList"
    )
    """License configuration operations that failed."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListFailuresForLicenseConfigurationOperationsResponseDict(TypedDict):
    license_operation_failure_list: NotRequired[list[LicenseOperationFailureDict]]
    next_token: NotRequired[str]
