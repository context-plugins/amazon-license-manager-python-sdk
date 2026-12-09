from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFailuresForLicenseConfigurationOperationsRequest(SdkBaseModel):
    license_configuration_arn: str = Field(alias="LicenseConfigurationArn")
    """Amazon Resource Name of the license configuration."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListFailuresForLicenseConfigurationOperationsRequestDict(TypedDict):
    license_configuration_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
