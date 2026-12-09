from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Instance(SdkBaseModel):
    ami_id: Optional[str] = Field(default=UNSET, alias="AmiId")
    """The AMI ID used to launch the instance."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceID")
    """The instance ID of the resource."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type of the resource."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountID")
    """The account ID which owns the instance."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the instance."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Region the instance is running in."""

    usage_operation: Optional[str] = Field(default=UNSET, alias="UsageOperation")
    """The usage operation of the instance. For more information, see For more information, see Usage operation values
    in the License Manager User Guide."""

    product_code: Optional[list[str]] = Field(default=UNSET, alias="ProductCode")
    """The product code for the instance. For more information, see Usage operation values in the License Manager User
    Guide ."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="LastUpdatedTime")
    """The time in which the last discovery updated the instance details."""

    subscription_name: Optional[str] = Field(default=UNSET, alias="SubscriptionName")
    """The name of the license subscription that the instance uses."""

    os_version: Optional[str] = Field(default=UNSET, alias="OsVersion")
    """The operating system software version that runs on your instance."""

    subscription_provider_create_time: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderCreateTime")
    """The timestamp when you registered the third-party Linux subscription provider for the subscription that the
    instance uses."""

    subscription_provider_update_time: Optional[str] = Field(default=UNSET, alias="SubscriptionProviderUpdateTime")
    """The timestamp from the last time that the instance synced with the registered third-party Linux subscription
    provider."""

    dual_subscription: Optional[str] = Field(default=UNSET, alias="DualSubscription")
    """Indicates that you have two different license subscriptions for the same software on your instance."""

    registered_with_subscription_provider: Optional[str] = Field(
        default=UNSET, alias="RegisteredWithSubscriptionProvider"
    )
    """Indicates that your instance uses a BYOL license subscription from a third-party Linux subscription provider that
    you've registered with License Manager."""


class InstanceDict(TypedDict):
    ami_id: NotRequired[str]
    instance_id: NotRequired[str]
    instance_type: NotRequired[str]
    account_id: NotRequired[str]
    status: NotRequired[str]
    region: NotRequired[str]
    usage_operation: NotRequired[str]
    product_code: NotRequired[list[str]]
    last_updated_time: NotRequired[str]
    subscription_name: NotRequired[str]
    os_version: NotRequired[str]
    subscription_provider_create_time: NotRequired[str]
    subscription_provider_update_time: NotRequired[str]
    dual_subscription: NotRequired[str]
    registered_with_subscription_provider: NotRequired[str]
