from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .active_directory_settings import ActiveDirectorySettings, ActiveDirectorySettingsDict


class ActiveDirectoryIdentityProvider(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The directory ID for an Active Directory identity provider."""

    active_directory_settings: Optional[ActiveDirectorySettings] = Field(default=UNSET, alias="ActiveDirectorySettings")
    active_directory_type: Optional[str] = Field(default=UNSET, alias="ActiveDirectoryType")
    """The type of Active Directory – either a self-managed Active Directory or an Amazon Web Services Managed Active
    Directory."""

    is_shared_active_directory: Optional[bool] = Field(default=UNSET, alias="IsSharedActiveDirectory")
    """Whether this directory is shared from an Amazon Web Services Managed Active Directory. The default value is
    false."""


class ActiveDirectoryIdentityProviderDict(TypedDict):
    directory_id: NotRequired[str]
    active_directory_settings: NotRequired[ActiveDirectorySettingsDict]
    active_directory_type: NotRequired[str]
    is_shared_active_directory: NotRequired[bool]
