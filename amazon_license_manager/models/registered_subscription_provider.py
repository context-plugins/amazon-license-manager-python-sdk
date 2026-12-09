from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisteredSubscriptionProvider(SdkBaseModel):
    subscription_provider_arn: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderArn")
    """The Amazon Resource Name (ARN) of the Linux subscription provider resource that you registered."""

    subscription_provider_source: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderSource")
    """A supported third-party Linux subscription provider. License Manager currently supports Red Hat subscriptions."""

    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretArn")
    """The Amazon Resource Name (ARN) of the Secrets Manager secret that stores your registered Linux subscription
    provider access token. For RHEL account subscriptions, this is the offline token."""

    subscription_provider_status: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderStatus")
    """Indicates the status of your registered Linux subscription provider access token from the last time License
    Manager retrieved subscription data. For RHEL account subscriptions, this is the status of the offline token."""

    subscription_provider_status_message: Optional[str] = Field(
        default=UNSET, alias="SubscriptionProviderStatusMessage"
    )
    """A detailed message that's associated with your BYOL subscription provider token status."""

    last_successful_data_retrieval_time: Optional[str] = Field(default=UNSET, alias="LastSuccessfulDataRetrievalTime")
    """The timestamp from the last time that License Manager accessed third-party subscription data for your account
    from your registered Linux subscription provider."""


class RegisteredSubscriptionProviderDict(TypedDict):
    subscription_provider_arn: NotRequired[str]
    subscription_provider_source: NotRequired[str]
    secret_arn: NotRequired[str]
    subscription_provider_status: NotRequired[str]
    subscription_provider_status_message: NotRequired[str]
    last_successful_data_retrieval_time: NotRequired[str]
