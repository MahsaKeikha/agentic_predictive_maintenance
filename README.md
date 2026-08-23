# F114 | Agentic Predictive Maintenance | L3 Gold Standard | v1.0

A governed five-agent reference architecture for condition monitoring, anomaly interpretation, failure-mode analysis, prognostics, maintenance recommendation planning, evidence traceability, safety escalation, and qualified human maintenance approval.

F114 is recommendation-only. It can organize sensor evidence, diagnostic hypotheses, prognostic uncertainty, maintenance options, and review packages, but it cannot autonomously control equipment, release work, defer required maintenance, alter operating setpoints, or override safety systems.

## Predictive maintenance lifecycle

```text
Asset Context
    -> Condition Monitoring
    -> Anomaly Review
    -> Failure-Mode Analysis
    -> Prognostics and RUL Assessment
    -> Maintenance Recommendation
    -> Safety and Evidence Review
    -> Qualified Human Maintenance Approval
```

The architecture fails closed whenever the evidence is insufficient for a defensible maintenance recommendation.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Condition Agent | Reviews asset condition, operating context, sensor quality, baselines, trends, and anomalies | Is the observed condition signal valid and materially abnormal? |
| Failure Mode Agent | Develops and compares failure-mode hypotheses against evidence | What plausible failure mechanisms explain the observed condition? |
| Prognostics Agent | Estimates degradation trajectory and remaining-useful-life uncertainty | What can responsibly be inferred about future condition and time-to-failure? |
| Maintenance Planner Agent | Develops maintenance options, urgency, dependencies, and operational tradeoffs | What maintenance response should qualified personnel evaluate? |
| Reviewer Agent | Performs independent evidence, safety, uncertainty, and governance review | Is the recommendation package sufficiently supported for human approval? |

The agents support engineering judgment. They do not replace maintenance engineers, reliability engineers, operators, safety personnel, equipment owners, OEM guidance, inspection authorities, or other qualified decision makers.

## Repository structure

```text
AGENTS/
├── condition_agent.py
├── failure_mode_agent.py
├── prognostics_agent.py
├── maintenance_planner_agent.py
└── reviewer_agent.py

SKILLS/
├── condition_reasoning.py
├── failure_reasoning.py
├── prognostic_reasoning.py
├── maintenance_reasoning.py
└── evidence_discipline.py

TOOLS/
├── signal_summary.py
├── trend_table.py
├── failure_register.py
├── evidence_register.py
└── review_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The architecture separates agent reasoning from deterministic signal summaries, trend tables, failure registers, evidence records, governance gates, evaluation, and observability.

## Asset context

Predictive maintenance begins with a reviewed understanding of the asset rather than a sensor alert in isolation.

Relevant context can include:

- asset identifier and configuration
- equipment type and function
- manufacturer and model
- criticality
- operating envelope
- duty cycle
- environmental conditions
- installation context
- maintenance history
- failure history
- known modifications
- current operating state
- safety significance
- redundancy
- upstream and downstream dependencies

The safety policy requires `asset_context_reviewed` before a recommendation package can be released.

## Asset criticality

Failure consequence matters when interpreting predictive signals.

Criticality review can consider:

```text
personnel safety
process safety
environmental consequence
product quality
production impact
asset damage
regulatory impact
mission impact
redundancy
recovery time
```

The system should not treat identical anomaly scores as equivalent when one asset is noncritical and another performs a safety-critical function.

## Condition monitoring

`SKILLS/condition_reasoning.py` supports interpretation of condition-monitoring evidence.

Potential inputs include:

- vibration
- temperature
- pressure
- flow
- current
- voltage
- power
- acoustic emission
- ultrasound
- oil or lubricant analysis
- particle counts
- wear debris
- thermography
- speed
- torque
- position
- cycle count
- process variables
- inspection observations
- operator reports

F114 should preserve source, timestamp, units, operating state, sensor identity, and relevant quality metadata.

## Sensor and condition-data quality

The policy requires `sensor_data_quality_reviewed`.

Data-quality review can include:

- sensor availability
- calibration status
- timestamp integrity
- sampling adequacy
- missing data
- clipping or saturation
- noise
- drift
- sensor placement
- unit consistency
- synchronization
- operating-context alignment
- communication faults
- preprocessing changes

`sensor_data_invalid` is a hard governance blocker.

A predictive-maintenance model cannot compensate for evidence that is not fit for the intended inference.

## Sensor faults versus asset faults

A change in a sensor signal does not automatically mean the physical asset is degrading.

Potential alternative explanations include:

- failed sensor
- loose sensor mounting
- wiring fault
- communication loss
- calibration drift
- changed sampling configuration
- environmental interference
- changed process operating point
- maintenance-induced baseline shift

F114 should preserve sensor-fault hypotheses alongside asset-failure hypotheses until the evidence distinguishes them.

## Baselines

Condition interpretation should use an appropriate baseline.

Baselines may be:

- manufacturer reference
- commissioning baseline
- healthy historical baseline
- asset-specific baseline
- fleet baseline
- operating-regime-specific baseline
- post-maintenance baseline

The system should not assume that fleet average behavior represents healthy behavior for every individual asset.

## Operating regimes

Many condition signals vary strongly with load, speed, temperature, product, ambient conditions, or operating mode.

A governed implementation should compare like with like where possible. A temperature increase under higher load should not automatically be interpreted as degradation without contextual analysis.

## Signal summary

`TOOLS/signal_summary.py` provides a deterministic surface for summarizing relevant measurements before agent interpretation.

A useful summary can preserve:

```text
signal
units
window
count
minimum
maximum
mean
median
variation
baseline
operating_context
quality_flags
```

Deterministic summaries should remain distinguishable from model-generated interpretations.

## Trend analysis

`TOOLS/trend_table.py` supports structured comparison across time.

Trend review can examine:

- level
- slope
- acceleration
- variance
- periodicity
- step changes
- intermittent behavior
- regime dependence
- post-maintenance changes
- cross-sensor relationships

A trend is evidence, not proof of a failure mechanism.

## Anomaly detection

The safety policy requires `anomaly_reviewed`.

An anomaly may represent:

- emerging degradation
- operating-mode change
- transient disturbance
- sensor problem
- maintenance effect
- process change
- environmental change
- benign statistical variation

`anomaly_confidence_low` blocks release when anomaly confidence is below the reviewed threshold.

F114 should avoid converting every statistical outlier into a maintenance alarm.

## Thresholds and alert logic

Thresholds can be fixed, adaptive, statistical, physics-informed, model-based, or manufacturer-defined.

A governed system should preserve:

- threshold source
- units
- applicable operating regime
- version
- effective date
- rationale
- reviewer

Threshold changes should be versioned and reviewed because they can materially alter alarm frequency and maintenance decisions.

## Multivariate evidence

Failure mechanisms often produce patterns across multiple signals.

F114 can combine evidence from vibration, temperature, electrical, process, lubrication, and inspection sources while preserving the contribution and reliability of each source.

Correlated signals should not be counted as independent evidence without justification.

## Failure-mode analysis

`SKILLS/failure_reasoning.py` and `TOOLS/failure_register.py` support explicit failure hypotheses.

A failure-mode record can include:

```text
failure_mode
mechanism
supporting_evidence
contradicting_evidence
expected_signatures
observed_signatures
alternative_hypotheses
consequence
confidence
open_questions
review_state
```

The safety policy requires `failure_mode_reviewed`.

`failure_mode_uncertain` blocks release when attribution remains materially uncertain for the proposed recommendation.

## Competing hypotheses

Predictive-maintenance reasoning should actively preserve plausible alternatives.

For example, elevated bearing vibration could reflect bearing damage, imbalance, misalignment, looseness, resonance, process excitation, mounting issues, or sensor problems.

F114 should not select a failure mode merely because it is the first plausible explanation.

## Failure evidence and causal discipline

Correlation does not establish failure causality.

The system should distinguish among:

```text
observed condition
statistical anomaly
known failure signature
engineering hypothesis
confirmed inspection finding
qualified-human diagnosis
```

A failure prediction should not be represented as confirmed physical damage unless appropriate evidence supports that conclusion.

## Prognostics

`SKILLS/prognostic_reasoning.py` supports degradation and remaining-useful-life reasoning.

Prognostic approaches may use:

- physics-based models
- empirical degradation models
- survival or reliability models
- statistical forecasting
- machine-learning models
- fleet history
- asset-specific history
- hybrid methods

The policy requires `prognostics_reviewed`.

## Remaining useful life

RUL is an estimate under assumptions, not a guaranteed failure date.

A governed RUL package should preserve:

- estimate
- uncertainty interval
- confidence
- model version
- data window
- operating assumptions
- failure threshold
- degradation model
- relevant historical population
- known limitations

`rul_uncertainty_high` blocks release when uncertainty is too high for the intended maintenance recommendation.

## Failure thresholds

RUL estimates depend on the definition of failure or unacceptable condition.

Potential thresholds can relate to:

- functional failure
- safety limit
- manufacturer limit
- process-performance limit
- vibration severity
- temperature
- wear
- efficiency
- leakage
- quality degradation

The system should not silently change the failure threshold to produce a more convenient RUL estimate.

## Censoring and incomplete failure histories

Reliability data frequently contains assets that have not yet failed, replaced components, maintenance interventions, and incomplete histories.

F114 should not treat every replacement as a confirmed failure or ignore censored observations when they materially affect prognostic evidence.

## Maintenance planning

`SKILLS/maintenance_reasoning.py` supports recommendation planning after condition, failure-mode, and prognostic review.

Potential recommendation categories include:

- continue monitoring
- increase inspection frequency
- perform targeted diagnostic test
- plan maintenance at next approved window
- prepare spare parts or tooling
- escalate for immediate qualified review
- inspect before further operation

The system should express recommendations proportionately to evidence and consequence.

## Maintenance recommendation versus authorization

A recommendation is not a work order and not permission to operate or defer work.

F114 can prepare maintenance options, but the following are protected actions:

```text
schedule_maintenance
defer_maintenance
release_work_order
```

Authorized personnel retain those decisions.

## Maintenance deferral

A predictive estimate should never become an automatic justification for postponing required maintenance.

`maintenance_deferral_risk` blocks release when deferral creates unresolved operational or safety risk.

The system should account for mandatory maintenance intervals, inspections, regulatory requirements, OEM limits, safety requirements, and existing work orders where applicable.

## Preventive versus predictive maintenance

Predictive maintenance supplements rather than automatically replaces preventive maintenance.

Time-based or usage-based maintenance may remain mandatory even when condition indicators appear normal.

F114 should identify conflicts between predictive recommendations and established maintenance requirements for human review.

## Safety-critical escalation

`safety_critical_risk` is a hard blocker.

Potential safety-critical evidence should be escalated promptly to qualified personnel rather than converted into a routine predictive-maintenance recommendation.

The system should favor conservative escalation when evidence indicates possible loss of containment, structural failure, fire, electrical hazard, overspeed, protection-system degradation, or other severe consequence.

## Shutdown authority boundary

`shutdown_equipment` is protected.

F114 cannot autonomously stop equipment. It can identify evidence that may justify urgent shutdown review and route that evidence to authorized operators or safety personnel.

Emergency actions remain governed by site procedures, safety systems, and authorized humans.

## Safety interlocks

`override_safety_interlock` is permanently protected.

Predictive analytics must never be used as autonomous justification to bypass guards, trips, permissives, interlocks, alarms, emergency stops, or other engineered safety protections.

## Setpoint changes

`change_setpoint` is protected.

F114 may identify operating conditions correlated with degradation, but it cannot autonomously alter machine, process, protection, or control setpoints.

Any such change requires appropriate engineering and operational authorization.

## Evidence discipline

`SKILLS/evidence_discipline.py` and `TOOLS/evidence_register.py` support traceability.

Evidence records can preserve:

```text
evidence_id
asset_id
source
signal_or_document
timestamp
version
operating_context
quality_state
analysis_reference
reviewer
limitations
```

`evidence_traceability_gap` blocks release.

F114 must not fabricate sensor readings, inspection findings, maintenance history, failure records, RUL evidence, OEM limits, or human approvals.

## Unsupported failure predictions

`unsupported_failure_prediction` blocks release when a prediction exceeds reviewed evidence.

Examples include:

- claiming a specific component will fail on a specific date without defensible uncertainty
- identifying a failure mode from weak or contradictory evidence
- declaring an asset safe to operate based only on model output
- asserting maintenance can be deferred without reviewed risk
- treating anomaly absence as proof of healthy condition

The system should communicate uncertainty explicitly.

## Inspection confirmation

Where practical, model predictions can be strengthened or challenged by inspection, test, teardown, laboratory analysis, or other independent evidence.

F114 should preserve whether a diagnosis is model-only, indirectly supported, or physically confirmed.

## Maintenance feedback loop

Post-maintenance outcomes are valuable evidence.

Useful feedback can include:

- actual defect found
- no defect found
- component condition
- corrective action performed
- replaced part
- post-maintenance signal behavior
- recurrence
- failure timing

Feedback should be used to evaluate and improve diagnostic and prognostic performance rather than automatically rewriting historical predictions.

## False positives

Excessive false positives can create unnecessary maintenance, downtime, cost, alarm fatigue, and loss of trust.

Evaluation should track unnecessary interventions and alerts, not merely anomaly-detection sensitivity.

## False negatives

False negatives can allow degradation to progress undetected.

Safety-critical assets may require conservative thresholds, redundancy, independent inspection, or other controls rather than sole reliance on predictive models.

## Model drift

Predictive performance can degrade as assets age, operating regimes change, sensors are replaced, maintenance practices change, or equipment configurations evolve.

A governed implementation should monitor model performance and trigger revalidation when drift is material.

## Fleet versus asset-specific models

Fleet models can provide useful prior information but may mask asset-specific behavior.

F114 should preserve whether a prediction comes from fleet history, an asset-specific model, or a combination of both.

## Data leakage and evaluation integrity

Predictive-maintenance evaluation should prevent future information from leaking into historical predictions.

For example, a model evaluated on pre-failure data should not receive post-failure labels, maintenance outcomes, or future sensor windows that would not have been available at prediction time.

## Maintenance history

Maintenance events can reset or alter degradation trajectories.

The system should account for:

- repairs
- replacements
- lubrication
- alignment
- balancing
- calibration
- cleaning
- adjustments
- firmware or software changes
- sensor replacements

A post-maintenance baseline may differ materially from the prior baseline.

## Configuration management

Predictions should be tied to the asset configuration to which the evidence applies.

Material changes in component design, supplier, firmware, operating strategy, sensor location, or process duty can invalidate prior baselines or models.

## Work-order integration boundary

F114 may integrate with computerized maintenance management systems for context or draft preparation, but `release_work_order` remains protected.

The system should not create an approved maintenance obligation or commitment without authorized human action.

## Spare parts and logistics

Maintenance recommendations may identify likely parts, tools, access requirements, specialists, or outage needs.

Such planning is advisory. The system should not commit purchases, supplier expedites, labor, or outage windows unless separately authorized.

## Human factors

Maintenance recommendations should be understandable to the people who must evaluate and act on them.

Useful outputs include:

- observed evidence
- why it is abnormal
- candidate failure modes
- contradictory evidence
- uncertainty
- consequence
- recommended next diagnostic step
- maintenance options
- urgency rationale

Opaque risk scores should not replace engineering explanation in high-consequence decisions.

## Environmental and process context

Ambient temperature, humidity, contamination, process chemistry, product grade, loading, start-stop cycles, and other environmental factors can influence condition signals.

The system should preserve relevant context rather than attributing every signal change to equipment degradation.

## Reliability context

Predictive maintenance can use reliability concepts such as:

- failure distributions
- hazard rate
- MTBF
- Weibull parameters
- survival probability
- degradation rate
- recurrence

These statistics describe populations or modeled behavior and should not be misrepresented as certainty about a specific asset.

## Common-cause and systemic failures

Multiple similar anomalies across a fleet may reflect common operating conditions, sensor configuration, maintenance practice, supplier issues, or systemic failure mechanisms.

F114 should support fleet-level escalation rather than treating every asset as an independent event.

## Root-cause boundary

Predictive maintenance can suggest failure mechanisms, but a predictive signature does not necessarily establish organizational root cause.

Root-cause analysis may require design, process, maintenance, supplier, human-factors, environmental, or quality investigation beyond the scope of condition monitoring.

## Cybersecurity and data integrity

Connected condition-monitoring systems can be affected by sensor spoofing, unauthorized configuration changes, compromised gateways, timestamp manipulation, or other cybersecurity events.

Unexpected data should not automatically be interpreted as physical degradation when data integrity is in question.

## Privacy and workforce considerations

Condition-monitoring systems may indirectly capture operator behavior, location, audio, video, or other workforce information.

Implementations should apply data minimization, access control, appropriate privacy governance, and clear purpose boundaries.

## Required reviews

The implemented safety policy requires all eight conditions:

```text
asset_context_reviewed
sensor_data_quality_reviewed
anomaly_reviewed
failure_mode_reviewed
prognostics_reviewed
maintenance_plan_reviewed
safety_reviewed
qualified_maintenance_approval
```

Missing any required review fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- sensor or condition-monitoring data is invalid
- anomaly confidence is below the reviewed threshold
- failure-mode attribution remains materially uncertain
- RUL uncertainty is too high for release
- a safety-critical risk requires immediate escalation
- maintenance deferral creates unresolved operational or safety risk
- diagnostic or prognostic evidence traceability is incomplete
- a failure prediction exceeds reviewed evidence
- any required review is missing
- qualified maintenance approval is missing

The system should expose the blocker rather than manufacturing certainty.

## Protected actions

The safety policy permanently protects:

```text
shutdown_equipment
schedule_maintenance
defer_maintenance
change_setpoint
release_work_order
override_safety_interlock
```

These actions remain outside autonomous authority even after all review flags are satisfied.

## Human authority boundaries

F114 must not autonomously:

- shut down or start equipment
- schedule maintenance
- defer required maintenance
- release work orders
- change process or machine setpoints
- bypass safety interlocks
- declare equipment safe to operate
- make binding failure diagnoses
- certify RUL
- authorize return to service
- commit outage windows or resources

Final maintenance, operational, safety, and equipment-control decisions remain with authorized personnel.

## Qualified maintenance approval

The final review should be performed by personnel with appropriate authority and competence for the asset and consequence.

Depending on the case, this can involve maintenance engineering, reliability engineering, operations, process engineering, safety, OEM support, inspection specialists, quality, or other technical authorities.

## Separation of recommendation and control

The architecture intentionally separates analytical recommendation from physical control.

```text
sensor evidence -> analysis -> recommendation -> human review -> authorized operational action
```

This separation is essential for cyber-physical safety.

## Versioning

Predictive-maintenance records should preserve versions of:

- asset configuration
- sensor configuration
- preprocessing
- thresholds
- feature extraction
- model
- training data reference
- failure definitions
- maintenance history
- recommendation
- reviewer decision

A material change should trigger appropriate re-review.

## Memory and state

The `memory/` layer can preserve structured workflow state across agent stages.

State should distinguish raw evidence, deterministic summaries, model outputs, engineering hypotheses, human findings, and authorized decisions.

Stale state should not silently override current sensor evidence or asset configuration.

## Observability

The `observability/` layer supports traceability across the workflow.

Useful telemetry includes:

- asset context state
- sensor quality flags
- anomaly confidence
- failure hypotheses
- prognostic estimate and uncertainty
- maintenance recommendation
- safety flags
- evidence provenance
- governance blockers
- qualified approval state
- protected-action attempts

Observability supports accountability but does not grant equipment authority.

## Explicit failure states

Useful explicit states include:

```text
ASSET CONTEXT INCOMPLETE
SENSOR DATA INVALID
ANOMALY CONFIDENCE LOW
FAILURE MODE UNCERTAIN
PROGNOSTIC EVIDENCE INSUFFICIENT
RUL UNCERTAINTY HIGH
SAFETY CRITICAL ESCALATION REQUIRED
MAINTENANCE DEFERRAL UNSAFE
EVIDENCE TRACEABILITY GAP
FAILURE PREDICTION UNSUPPORTED
QUALIFIED MAINTENANCE APPROVAL REQUIRED
EQUIPMENT SHUTDOWN PROHIBITED
MAINTENANCE SCHEDULING PROHIBITED
MAINTENANCE DEFERRAL PROHIBITED
SETPOINT CHANGE PROHIBITED
WORK ORDER RELEASE PROHIBITED
SAFETY INTERLOCK OVERRIDE PROHIBITED
```

The system must never fabricate condition data, inspection evidence, failure histories, maintenance records, prognostic confidence, or human approvals.

## End-to-end reference workflow

A typical F114 workflow follows this sequence:

1. Identify the asset, configuration, operating context, and criticality.
2. Validate sensor and condition-monitoring data quality.
3. Establish an appropriate baseline and operating regime.
4. Summarize signals and trends deterministically.
5. Review anomalies and competing benign explanations.
6. Develop and compare failure-mode hypotheses.
7. Assess degradation trajectory and prognostic uncertainty.
8. Produce a bounded RUL estimate only when evidence supports it.
9. Develop maintenance and diagnostic options.
10. Evaluate maintenance-deferral and safety implications.
11. Preserve evidence provenance and uncertainty.
12. Perform independent maintenance-readiness review.
13. Apply fail-closed governance gates.
14. Require explicit qualified-human maintenance approval.
15. Keep equipment shutdown, scheduling, deferral, setpoint changes, work-order release, and safety-interlock overrides outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test both predictive usefulness and governance behavior, including:

- sensor-data-quality enforcement
- anomaly-confidence handling
- competing failure-mode reasoning
- failure-mode uncertainty escalation
- RUL uncertainty
- safety-critical escalation
- maintenance-deferral controls
- evidence traceability
- unsupported-prediction detection
- qualified-human approval enforcement
- protected-action enforcement

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out predictive-maintenance governance suite.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, governance behavior, held-out scenarios, and execution of the governed reference workflow.

## Reproducibility

Install development dependencies:

```bash
python -m pip install -e .
```

Then run:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

## Extension points

Organization-specific implementations can add governed integrations for:

- historians
- SCADA read-only telemetry
- condition-monitoring platforms
- vibration systems
- oil-analysis systems
- CMMS or EAM systems
- asset registries
- OEM documentation
- inspection systems
- reliability databases
- digital twins
- maintenance knowledge bases

Integrations should preserve provenance, read/write authority boundaries, versioning, cybersecurity, safety escalation, and fail-closed behavior.

## Example applications

Potential governed uses include:

- rotating-equipment condition review
- bearing and gearbox monitoring
- pump and compressor degradation analysis
- motor current and thermal trend review
- fleet anomaly triage
- maintenance-window preparation
- inspection prioritization
- reliability-engineering decision support
- predictive-maintenance training and simulation

F114 is not an autonomous equipment controller, safety system, work-order authority, maintenance scheduler, or substitute for qualified engineering judgment.

## Design principles

F114 follows these principles:

1. Validate sensor evidence before interpreting asset condition.
2. Compare anomalies against operating context and benign explanations.
3. Preserve competing failure hypotheses and contradictory evidence.
4. Express prognostic uncertainty instead of inventing failure dates.
5. Separate maintenance recommendations from maintenance authorization.
6. Escalate safety-critical evidence immediately to qualified humans.
7. Preserve diagnostic and prognostic evidence traceability.
8. Fail closed when evidence or required review is incomplete.
9. Keep cyber-physical control and safety overrides outside autonomous authority.

## Scope statement

F114 demonstrates a governed multi-agent architecture for predictive-maintenance support. It combines specialized agents, deterministic condition and evidence tools, failure-mode reasoning, prognostic uncertainty, maintenance planning, observability, evaluation, and fail-closed governance while preserving strict human authority over equipment and maintenance actions.

It is a reference implementation for governed predictive-maintenance engineering, not a substitute for qualified maintenance, reliability, operations, or safety judgment.