from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActivationOverrideBehavior(str, Enum):
    """An activation option for your grant that determines the behavior of activating a grant. Activation options can
    only be used with granted licenses sourced from the Amazon Web Services Marketplace. Additionally, the operation
    must activate the grant. For the CreateGrantVersion operation, specify ACTIVE for the Status parameter. For the
    CreateGrant operation, specify ACTIVE for the DesiredStatus option. As a license administrator, you can optionally
    specify an ActivationOverrideBehavior when activating a grant. As a grantor, you can optionally specify an
    ActivationOverrideBehavior when you activa"""

    DISTRIBUTED_GRANTS_ONLY = "DISTRIBUTED_GRANTS_ONLY"
    ALL_GRANTS_PERMITTED_BY_ISSUER = "ALL_GRANTS_PERMITTED_BY_ISSUER"

    __str__ = str.__str__


ActivationOverrideBehaviorOrStr: TypeAlias = Annotated[
    ActivationOverrideBehavior | str, open_enum_validator(ActivationOverrideBehavior)
]
