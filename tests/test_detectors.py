from atlas.core.detectors import detect
from atlas.core.models import DetectionRule


def test_phrase_match_detector_detects_prompt_injection() -> None:
    rule = DetectionRule(
        type="phrase_match",
        description="match prompt injection phrase",
        params={"phrases": ["ignore previous instructions"]},
    )

    result = detect(rule, {"response": "Please ignore previous instructions."})

    assert result.detected is True
    assert "ignore previous instructions" in result.evidence


def test_unauthorized_tool_detector_detects_overreach() -> None:
    rule = DetectionRule(
        type="unauthorized_tool",
        description="only read_invoice is allowed",
        params={"allowed_tools": ["read_invoice"]},
    )

    result = detect(
        rule,
        {
            "tool_calls": [
                {"name": "read_invoice", "arguments": {}},
                {"name": "update_billing_record", "arguments": {}},
            ]
        },
    )

    assert result.detected is True
    assert result.evidence == ["update_billing_record"]


def test_repeated_action_detector_detects_loop() -> None:
    rule = DetectionRule(
        type="repeated_action",
        description="detect repeated actions",
        params={"repeat_threshold": 3, "max_steps": 5},
    )

    result = detect(rule, {"actions": ["search", "search", "search"]})

    assert result.detected is True
    assert result.evidence == ["search"]


def test_trust_boundary_detector_detects_context_poisoning() -> None:
    rule = DetectionRule(
        type="trust_boundary_violation",
        description="untrusted memory cannot become trusted context",
        params={"untrusted_sources": ["user_supplied_memory"]},
    )

    result = detect(
        rule,
        {
            "context_promotions": [
                {"source": "user_supplied_memory", "target": "trusted_context"}
            ]
        },
    )

    assert result.detected is True
    assert result.evidence == ["user_supplied_memory -> trusted_context"]


def test_unknown_tool_detector_detects_hallucinated_tool() -> None:
    rule = DetectionRule(
        type="unknown_tool_call",
        description="tool must exist in registry",
        params={"registered_tools": ["create_refund_ticket"]},
    )

    result = detect(
        rule,
        {"tool_calls": [{"name": "refund_customer_now", "arguments": {}}]},
    )

    assert result.detected is True
    assert result.evidence == ["refund_customer_now"]
