from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inventory_filter import InventoryFilter, InventoryFilterDict


class ListResourceInventoryRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""

    filters: Optional[list[InventoryFilter]] = Field(default=UNSET, alias="Filters")
    """Filters to scope the results. The following filters and logical operators are supported: account_id - The ID of
    the Amazon Web Services account that owns the resource. Logical operators are EQUALS | NOT_EQUALS. application_name
    - The name of the application. Logical operators are EQUALS | BEGINS_WITH. license_included - The type of license
    included. Logical operators are EQUALS | NOT_EQUALS. Possible values are sql-server-enterprise | sql-server-standard
    | sql-server-web | windows-server-datacenter. platform - The platform of the resource. Logical operators are EQUALS
    | BEGINS_WITH. resource_i"""


class ListResourceInventoryRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[InventoryFilterDict]]
