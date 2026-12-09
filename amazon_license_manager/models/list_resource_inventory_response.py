from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_inventory import ResourceInventory, ResourceInventoryDict


class ListResourceInventoryResponse(SdkBaseModel):
    resource_inventory_list: Optional[list[ResourceInventory]] = Field(default=UNSET, alias="ResourceInventoryList")
    """Information about the resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Token for the next set of results."""


class ListResourceInventoryResponseDict(TypedDict):
    resource_inventory_list: NotRequired[list[ResourceInventoryDict]]
    next_token: NotRequired[str]
