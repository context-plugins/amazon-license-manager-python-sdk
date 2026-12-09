from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScriptRuleStatement(SdkBaseModel):
    key_to_match: str = Field(alias="KeyToMatch")
    """Key name to match against in the script rule evaluation."""

    script: str = Field(alias="Script")
    """Script code used to evaluate the rule condition."""


class ScriptRuleStatementDict(TypedDict):
    key_to_match: str
    script: str
