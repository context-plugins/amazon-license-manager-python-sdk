from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListUsageForLicenseConfigurationRequest(SdkBaseModel):
    license_configuration_arn: str = Field(alias="LicenseConfigurationArn")
    """Amazon Resource Name (ARN) of the license configuration."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters to scope the results. The following filters and logical operators are supported: resourceArn - The ARN of
    the license configuration resource. resourceType - The resource type (EC2_INSTANCE | EC2_HOST | EC2_AMI |
    SYSTEMS_MANAGER_MANAGED_INSTANCE). resourceAccount - The ID of the account that owns the resource."""


class ListUsageForLicenseConfigurationRequestDict(TypedDict):
    license_configuration_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
