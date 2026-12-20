from orchestration.orchestrator import orchestrate


def test_all_specialists_report_before_release():
    result = orchestrate({"objective": "x", "context": {}})
    reports = result["results"]
    assert len(reports) == 5
    assert {report["agent"] for report in reports} == {
        "failure_mode",
        "maintenance_planner",
        "prognostics",
        "reviewer",
        "condition",
    }
    assert result["release_allowed"] is False
    assert result["governance"]["allowed"] is False
