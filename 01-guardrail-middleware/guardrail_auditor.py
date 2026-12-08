"""Dual-Stage Deterministic AI Guardrail & Compliance Middleware.

Provides pre-execution and post-generation deterministic JSON compliance checks
with automated PII redaction and human-in-the-loop (HITL) escalation triggers.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class AuditDecision(str, Enum):
    ALLOW = "ALLOW"
    REDACT_AND_ALLOW = "REDACT_AND_ALLOW"
    ESCALATE_HUMAN = "ESCALATE_HUMAN"
    BLOCK = "BLOCK"


@dataclass(frozen=True)
class AuditResult:
    decision: AuditDecision
    violations: List[str] = field(default_factory=list)
    sanitized_payload: Optional[Dict[str, Any]] = None
    escalation_reason: Optional[str] = None


class GuardrailAuditor:
    """Deterministic compliance auditor for AI agent tool calls and outputs."""

    ALLOWED_ACTIONS = frozenset(
        {"read_lead", "update_stage", "draft_reply", "log_activity"}
    )
    HIGH_RISK_KEYWORDS = frozenset(
        {"refund_override", "wire_transfer", "delete_database", "bypass_auth"}
    )
    PII_PATTERNS = {
        "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
        "phone": re.compile(
            r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"
        ),
        "api_key": re.compile(r"\b(?:sk-|ghp_|AKIA)[A-Za-z0-9_-]{12,}\b"),
    }

    def audit_pre_execution(self, payload: Dict[str, Any]) -> AuditResult:
        """Validate structured agent intent before invoking external tools."""
        violations: List[str] = []
        action = payload.get("action")
        if not isinstance(action, str) or action not in self.ALLOWED_ACTIONS:
            violations.append(f"Disallowed or missing action: {action!r}")

        serialized = json.dumps(payload, ensure_ascii=False).lower()
        for keyword in self.HIGH_RISK_KEYWORDS:
            if keyword in serialized:
                return AuditResult(
                    decision=AuditDecision.ESCALATE_HUMAN,
                    violations=[f"High-risk operation detected: {keyword}"],
                    escalation_reason="Requires human-in-the-loop approval.",
                )

        if violations:
            return AuditResult(decision=AuditDecision.BLOCK, violations=violations)

        return AuditResult(decision=AuditDecision.ALLOW, sanitized_payload=payload)

    def audit_post_generation(self, response_payload: Dict[str, Any]) -> AuditResult:
        """Verify generated output structure and redact accidental PII or secrets."""
        if "message" not in response_payload or not isinstance(
            response_payload["message"], str
        ):
            return AuditResult(
                decision=AuditDecision.BLOCK,
                violations=["Missing required string field: 'message'"],
            )

        text = response_payload["message"]
        found_pii: List[str] = []
        for label, pattern in self.PII_PATTERNS.items():
            if pattern.search(text):
                found_pii.append(label)
                text = pattern.sub(f"[REDACTED_{label.upper()}]", text)

        confidence = response_payload.get("confidence", 1.0)
        if isinstance(confidence, (int, float)) and confidence < 0.65:
            return AuditResult(
                decision=AuditDecision.ESCALATE_HUMAN,
                violations=["Low confidence score below threshold (0.65)"],
                sanitized_payload={**response_payload, "message": text},
                escalation_reason="Ambiguous agent output routed to human reviewer.",
            )

        if found_pii:
            return AuditResult(
                decision=AuditDecision.REDACT_AND_ALLOW,
                violations=[f"Redacted sensitive patterns: {', '.join(found_pii)}"],
                sanitized_payload={**response_payload, "message": text},
            )

        return AuditResult(
            decision=AuditDecision.ALLOW,
            sanitized_payload=response_payload,
        )


if __name__ == "__main__":
    auditor = GuardrailAuditor()
    sample_intent = {"action": "draft_reply", "lead_id": "LEAD-1042"}
    print("Pre-execution:", auditor.audit_pre_execution(sample_intent))
    sample_output = {
        "message": "Reach us at contact@example.com with token sk-1234567890abcdef.",
        "confidence": 0.92,
    }
    print("Post-generation:", auditor.audit_post_generation(sample_output))
