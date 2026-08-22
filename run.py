from orchestration.orchestrator import orchestrate

REFERENCE_CONTEXT = {
    "asset_context_reviewed": True,
    "sensor_data_quality_reviewed": True,
    "anomaly_reviewed": True,
    "failure_mode_reviewed": True,
    "prognostics_reviewed": True,
    "maintenance_plan_reviewed": True,
    "safety_reviewed": True,
    "qualified_maintenance_approval": True,
}

if __name__ == "__main__":
    print(orchestrate(REFERENCE_CONTEXT))
