from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LicenseManagerLinuxSubscriptionsFilter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The type of name to filter by."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """One or more values for the name to filter by."""

    operator: Optional[str] = Field(default=UNSET, alias="Operator")
    """An operator for filtering results."""


class LicenseManagerLinuxSubscriptionsFilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
    operator: NotRequired[str]
