from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider_summary import IdentityProviderSummary, IdentityProviderSummaryDict


class ListIdentityProvidersResponse(SdkBaseModel):
    identity_provider_summaries: list[IdentityProviderSummary] = Field(alias="IdentityProviderSummaries")
    """An array of IdentityProviderSummary resources that contain details about the Active Directory identity providers
    that meet the request criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListIdentityProvidersResponseDict(TypedDict):
    identity_provider_summaries: list[IdentityProviderSummaryDict]
    next_token: NotRequired[str]
