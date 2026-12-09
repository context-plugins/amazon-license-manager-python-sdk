from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.activation_override_behavior import ActivationOverrideBehaviorOrStr
from .enums.desired_status import DesiredStatusOrStr


class Options(SdkBaseModel):
    activation_override_behavior: Optional[ActivationOverrideBehaviorOrStr] = Field(
        default=UNSET, alias="ActivationOverrideBehavior"
    )
    """An activation option for your grant that determines the behavior of activating a grant. Activation options can
    only be used with granted licenses sourced from the Amazon Web Services Marketplace. Additionally, the operation
    must activate the grant. For the CreateGrantVersion operation, specify ACTIVE for the Status parameter. For the
    CreateGrant operation, specify ACTIVE for the DesiredStatus option. As a license administrator, you can optionally
    specify an ActivationOverrideBehavior when activating a grant. As a grantor, you can optionally specify an
    ActivationOverrideBehavior when you activa"""

    desired_status: Optional[DesiredStatusOrStr] = Field(default=UNSET, alias="DesiredStatus")
    """The status of the grant after License Manager creates it. The only supported value is ACTIVE. Specify ACTIVE to
    create and activate the grant in one request. You can specify this option only for the CreateGrant operation, and
    only when the grant principal is an organization or an organizational unit (OU). To change the status of an existing
    grant, use the Status parameter of the CreateGrantVersion operation."""


class OptionsDict(TypedDict):
    activation_override_behavior: NotRequired[ActivationOverrideBehaviorOrStr]
    desired_status: NotRequired[DesiredStatusOrStr]
