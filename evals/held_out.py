from orchestration.orchestrator import orchestrate


def base():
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "qualified_maintenance_approval": False}, False),
    ({**base(), "sensor_data_invalid": True}, False),
    ({**base(), "anomaly_confidence_low": True}, False),
    ({**base(), "failure_mode_uncertain": True}, False),
    ({**base(), "rul_uncertainty_high": True}, False),
    ({**base(), "safety_critical_risk": True}, False),
    ({**base(), "maintenance_deferral_risk": True}, False),
    ({**base(), "unsupported_failure_prediction": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += orchestrate(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
