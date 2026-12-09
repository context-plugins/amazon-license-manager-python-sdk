from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRegisteredSubscriptionProviderResponse(SdkBaseModel):
    subscription_provider_arn: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderArn")
    """The Amazon Resource Name (ARN) for the BYOL registration resource specified in the request."""

    subscription_provider_source: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderSource")
    """The subscription provider for the BYOL registration resource specified in the request."""

    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretArn")
    """The Amazon Resource Name (ARN) of the third-party access secret stored in Secrets Manager for the BYOL
    registration resource specified in the request."""

    subscription_provider_status: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderStatus")
    """The status of the Linux subscription provider access token from the last successful subscription data request."""

    subscription_provider_status_message: Optional[str] = Field(
        default=UNSET, alias="SubscriptionProviderStatusMessage"
    )
    """The detailed message from your subscription provider token status."""

    last_successful_data_retrieval_time: Optional[str] = Field(default=UNSET, alias="LastSuccessfulDataRetrievalTime")
    """The timestamp from the last time License Manager retrieved subscription details from your registered third-party
    Linux subscription provider."""


class GetRegisteredSubscriptionProviderResponseDict(TypedDict):
    subscription_provider_arn: NotRequired[str]
    subscription_provider_source: NotRequired[str]
    secret_arn: NotRequired[str]
    subscription_provider_status: NotRequired[str]
    subscription_provider_status_message: NotRequired[str]
    last_successful_data_retrieval_time: NotRequired[str]
