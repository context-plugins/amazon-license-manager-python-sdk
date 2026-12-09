from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .identity_provider import IdentityProvider, IdentityProviderDict


class ProductUserSummary(SdkBaseModel):
    username: str = Field(alias="Username")
    """The user name from the identity provider for this product user."""

    product: str = Field(alias="Product")
    """The name of the user-based subscription product."""

    identity_provider: IdentityProvider = Field(alias="IdentityProvider")
    """Exactly one member is set."""

    status: str = Field(alias="Status")
    """The status of a product for this user."""

    product_user_arn: Optional[str] = Field(default=UNSET, alias="ProductUserArn")
    """The Amazon Resource Name (ARN) for this product user."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message for a product for this user."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain name of the Active Directory that contains the user information for the product subscription."""

    subscription_start_date: Optional[str] = Field(default=UNSET, alias="SubscriptionStartDate")
    """The start date of a subscription."""

    subscription_end_date: Optional[str] = Field(default=UNSET, alias="SubscriptionEndDate")
    """The end date of a subscription."""

    license_expiration_date: Optional[str] = Field(default=UNSET, alias="LicenseExpirationDate")
    """The expiration date of the license associated with this subscription, in ISO 8601 UTC format (for example,
    2025-03-15T00:00:00Z). This field applies only to subscriptions that use license server endpoints, such as Remote
    Desktop Services (RDS) Subscriber Access License (SAL). It returns null for products that don't use license-based
    subscriptions."""


class ProductUserSummaryDict(TypedDict):
    username: str
    product: str
    identity_provider: IdentityProviderDict
    status: str
    product_user_arn: NotRequired[str]
    status_message: NotRequired[str]
    domain: NotRequired[str]
    subscription_start_date: NotRequired[str]
    subscription_end_date: NotRequired[str]
    license_expiration_date: NotRequired[str]
