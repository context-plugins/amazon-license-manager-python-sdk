from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .identity_provider_summary import IdentityProviderSummary, IdentityProviderSummaryDict


class UpdateIdentityProviderSettingsResponse(SdkBaseModel):
    identity_provider_summary: IdentityProviderSummary = Field(alias="IdentityProviderSummary")


class UpdateIdentityProviderSettingsResponseDict(TypedDict):
    identity_provider_summary: IdentityProviderSummaryDict
