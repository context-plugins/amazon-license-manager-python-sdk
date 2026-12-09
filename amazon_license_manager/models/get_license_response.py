from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .license import License, LicenseDict


class GetLicenseResponse(SdkBaseModel):
    license: Optional[License] = Field(default=UNSET, alias="License")


class GetLicenseResponseDict(TypedDict):
    license: NotRequired[LicenseDict]
