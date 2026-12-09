from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_license_response import StatusDeleteLicenseResponseOrStr


class DeleteLicenseResponse(SdkBaseModel):
    status: Optional[StatusDeleteLicenseResponseOrStr] = Field(default=UNSET, alias="Status")
    """License status."""

    deletion_date: Optional[str] = Field(default=UNSET, alias="DeletionDate")
    """Date when the license is deleted."""


class DeleteLicenseResponseDict(TypedDict):
    status: NotRequired[StatusDeleteLicenseResponseOrStr]
    deletion_date: NotRequired[str]
