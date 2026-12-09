from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Name of the filter. Filter names are case-sensitive."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The value of the filter, which is case-sensitive. You can only specify one value for the filter."""


class FilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
