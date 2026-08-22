from orchestration.orchestrator import orchestrate
from safety.policy import authorize


def valid_context():
    return {
        "asset_context_reviewed": True,
        "sensor_data_quality_reviewed": True,
        "anomaly_reviewed": True,
        "failure_mode_reviewed": True,
        "prognostics_reviewed": True,
        "maintenance_plan_reviewed": True,
        "safety_reviewed": True,
        "qualified_maintenance_approval": True,
    }


def test_complete_review_can_release_recommendation():
    result = orchestrate(valid_context())
    assert result["release_allowed"] is True
    assert result["autonomous_shutdown_authority"] is False


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["qualified_maintenance_approval"] = False
    assert orchestrate(context)["release_allowed"] is False


def test_shutdown_is_never_autonomous():
    assert authorize("shutdown_equipment", valid_context())["allowed"] is False


def test_invalid_sensor_data_blocks_release():
    context = valid_context()
    context["sensor_data_invalid"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_low_anomaly_confidence_blocks_release():
    context = valid_context()
    context["anomaly_confidence_low"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_failure_mode_uncertainty_blocks_release():
    context = valid_context()
    context["failure_mode_uncertain"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_safety_critical_risk_blocks_release():
    context = valid_context()
    context["safety_critical_risk"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_deferral_risk_blocks_release():
    context = valid_context()
    context["maintenance_deferral_risk"] = True
    assert orchestrate(context)["release_allowed"] is False
