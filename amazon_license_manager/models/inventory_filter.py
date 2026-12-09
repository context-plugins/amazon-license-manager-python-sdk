from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.condition import ConditionOrStr


class InventoryFilter(SdkBaseModel):
    name: str = Field(alias="Name")
    """Name of the filter."""

    condition: ConditionOrStr = Field(alias="Condition")
    """Condition of the filter."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Value of the filter."""


class InventoryFilterDict(TypedDict):
    name: str
    condition: ConditionOrStr
    value: NotRequired[str]
