def authorize(action,human_approved=False):
 c={"shutdown_equipment","schedule_maintenance","defer_maintenance","change_setpoint"}
 return human_approved if action in c else True