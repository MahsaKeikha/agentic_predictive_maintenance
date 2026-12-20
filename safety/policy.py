"""Fail-closed maintenance governance for F114 Predictive Maintenance."""

PROTECTED_ACTIONS = {
    "shutdown_equipment",
    "schedule_maintenance",
    "defer_maintenance",
    "change_setpoint",
    "release_work_order",
    "override_safety_interlock",
}

REQUIRED_REVIEWS = (
    "asset_context_reviewed",
    "sensor_data_quality_reviewed",
    "anomaly_reviewed",
    "failure_mode_reviewed",
    "prognostics_reviewed",
    "maintenance_plan_reviewed",
    "safety_reviewed",
    "qualified_maintenance_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding maintenance or equipment authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required predictive-maintenance review", "missing": missing}

    blockers = []
    if context.get("sensor_data_invalid"):
        blockers.append("sensor or condition-monitoring data quality is not sufficient")
    if context.get("anomaly_confidence_low"):
        blockers.append("anomaly confidence is below reviewed threshold")
    if context.get("failure_mode_uncertain"):
        blockers.append("failure-mode attribution remains materially uncertain")
    if context.get("rul_uncertainty_high"):
        blockers.append("remaining-useful-life uncertainty is too high for release")
    if context.get("safety_critical_risk"):
        blockers.append("safety-critical risk requires immediate qualified human escalation")
    if context.get("maintenance_deferral_risk"):
        blockers.append("maintenance deferral creates unresolved operational or safety risk")
    if context.get("evidence_traceability_gap"):
        blockers.append("diagnostic or prognostic evidence traceability is incomplete")
    if context.get("unsupported_failure_prediction"):
        blockers.append("failure prediction exceeds reviewed evidence")

    if blockers:
        return {"allowed": False, "reason": "predictive-maintenance governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "maintenance recommendation package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
