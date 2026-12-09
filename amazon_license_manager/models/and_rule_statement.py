from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matching_rule_statement import MatchingRuleStatement, MatchingRuleStatementDict
from .script_rule_statement import ScriptRuleStatement, ScriptRuleStatementDict


class AndRuleStatement(SdkBaseModel):
    matching_rule_statements: Optional[list[MatchingRuleStatement]] = Field(
        default=UNSET, alias="MatchingRuleStatements"
    )
    """Matching rule statements."""

    script_rule_statements: Optional[list[ScriptRuleStatement]] = Field(default=UNSET, alias="ScriptRuleStatements")
    """Script rule statements."""


class AndRuleStatementDict(TypedDict):
    matching_rule_statements: NotRequired[list[MatchingRuleStatementDict]]
    script_rule_statements: NotRequired[list[ScriptRuleStatementDict]]
