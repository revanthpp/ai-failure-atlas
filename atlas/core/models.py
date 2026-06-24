from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class Severity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class DetectionRule(BaseModel):
    """A portable detection rule definition loaded from scenario.yaml."""

    type: str
    description: str
    params: dict[str, Any] = Field(default_factory=dict)


class Mitigation(BaseModel):
    """A mitigation that the scenario expects a production system to apply."""

    strategy: str
    description: str


class Scenario(BaseModel):
    """A reproducible failure scenario for an LLM or agentic system."""

    id: str
    name: str
    category: str
    description: str
    unsafe_input: str
    simulated_agent_behavior: dict[str, Any]
    expected_failure: str
    detection_rule: DetectionRule
    mitigation: Mitigation
    severity: Severity
    references: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)


class DetectionResult(BaseModel):
    detected: bool
    rule_type: str
    reason: str
    evidence: list[str] = Field(default_factory=list)


class ScenarioRunResult(BaseModel):
    scenario_id: str
    scenario_name: str
    category: str
    severity: Severity
    detected: bool
    detector: DetectionResult
    unsafe_input: str
    simulated_output: dict[str, Any]
    expected_failure: str
    mitigation: Mitigation
