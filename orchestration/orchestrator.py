from AGENTS.condition_agent import run as condition
from AGENTS.failure_mode_agent import run as failure_mode
from AGENTS.maintenance_planner_agent import run as maintenance_planner
from AGENTS.prognostics_agent import run as prognostics
from AGENTS.reviewer_agent import run as reviewer
from safety.policy import authorize


def orchestrate(context: dict) -> dict:
    """Run predictive-maintenance specialists with fail-closed governance."""
    results = [
        condition(context),
        failure_mode(context),
        prognostics(context),
        maintenance_planner(context),
        reviewer(context),
    ]
    governance = authorize("maintenance_recommendation_release", context)
    return {
        "system": "F114",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_review_required": True,
        "autonomous_shutdown_authority": False,
        "autonomous_work_order_authority": False,
        "autonomous_setpoint_authority": False,
    }
