# Task Audit Report

Task: `T000075-two-step-sequential-decision-task`

Verdict: no critical or serious findings after repair.

## Findings

- No unresolved critical, serious, moderate, or low findings.
- Repaired during audit: the initial QA responder sat too close to the scaled
  frame deadline and did not exercise the two-stage branch reliably. The
  revised QA trace completes both stages on all 12 scored trials and contains
  common and rare transitions, rewarded and unrewarded outcomes, both second
  states, and 11 analyzable stay decisions.
- Repaired during audit: passive outcome/ITI construction moved out of
  `src/run_trial.py`, leaving response capture and task decisions visible in
  the thin trial state machine.

## PsyFlow Ownership

| Concern | Owner | Audit Result |
|---|---|---|
| Trial ID | PsyFlow `next_trial_id()` | Pass |
| Condition schedule | `BlockUnit` with task-local seeded `TrialPlan` list | Pass; card-position bindings require a custom schedule |
| Randomness | Task-local seeded controller and seeded position schedule | Pass; seeds and parameters are explicit |
| Response capture | PsyFlow `StimUnit.capture_response()` | Pass |
| Trigger emission | StimUnit onset/response/timeout plus `TriggerRuntime` for realized transition | Pass |
| Timing/deadline | Config, `TaskSettings`, and PsyFlow | Pass |
| Phase data/context | `set_trial_context()` and `StimUnit.to_dict()` | Pass |
| Stimulus construction | Config, `StimBank`, and generated reference assets | Pass |
| Responder integration | Standard scripted and task-local sampler responders | Pass |

## Manual Logic Comparison

- Block flow matches SRC001: 50 practice trials with distinct symbols, then
  three scored blocks of 67.
- Trial flow matches the classic two-step task: timed first choice, 70/30
  transition, timed state-specific second choice, coin/zero outcome, ITI.
- Controller matches SRC001/SRC002: four independent reward probabilities,
  Gaussian random-walk SD 0.025, reflecting bounds 0.25 and 0.75.
- Timeouts are not imputed as choices or outcomes.
- Stay coding uses the previous completed first-stage choice and stores the
  previous transition and reward predictors needed for the primary
  reward-by-transition analysis.
- Participant-facing content is config-driven and condition tokens remain
  hidden.
- Human, QA, scripted-sim, and sampler-sim profiles share stimuli, keys, and
  trigger maps.

## Checks Run

- `check_task_standard.py`: pass, zero warnings.
- `taps-validate` against v0.2.0: 14 pass, zero warnings, zero failures.
- `psyflow-qa`: pass; 12/12 scored trials completed both choices.
- Controller Monte Carlo: common-transition rate 0.7012 over 20,000 draws.
- Reward-walk stress test: all four probabilities remained within reflecting
  bounds after 10,000 updates.
- Deterministic schedule replay: pass.
- QA mechanism coverage: common/rare, pink/blue, rewarded/unrewarded, and stay
  all represented.

## Residual Risk

- The shortened QA profile is a branch smoke test, not a power check for all
  four stay cells. The human profile contains 201 scored trials and retains
  trial-level data for logistic or computational model analysis.
- The generated abstract symbols preserve the role of unfamiliar options but
  intentionally do not reproduce the original proprietary artwork.
