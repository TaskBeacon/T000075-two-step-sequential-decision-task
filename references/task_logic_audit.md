# Task Logic Audit

## 1. Paradigm Intent

- Task: classic two-step sequential decision task.
- Construct: relative influence of model-based and model-free reinforcement
  learning on sequential choices.
- Manipulation: whether the first-stage choice produces a common (70%) or rare
  (30%) transition, crossed with whether the selected second-stage action is
  rewarded.
- Primary measure: probability of repeating the previous first-stage action
  as a function of previous reward and transition type.
- Model-based signature: a reward-by-transition interaction on first-stage
  stay probability.
- Model-free signature: a main effect of reward on first-stage stay
  probability.
- Primary protocol source: SRC001. SRC002 formalizes the original task and its
  interpretation; SRC003 supports behavioral web use and individual-difference
  analysis.

## 2. Block/Trial Workflow

### Block Structure

- One practice block of 50 trials using a separate set of card symbols.
- Three scored blocks of 67 trials each, for 201 scored trials total.
- Practice and scored phases use independent reward controllers so learned
  practice values do not leak into scored trials.
- First-stage and second-stage option positions are pseudorandomized on every
  trial using a deterministic seed.
- A custom trial schedule is required because each card identity must remain
  bound to its left/right position while transition and reward outcomes remain
  stateful at runtime.

### Trial State Machine

1. Fixation:
   - Centered plus for 500 ms; no response.
2. First-stage choice:
   - Two gold cards appear left and right.
   - F selects the left card and J selects the right card.
   - Response window is 2 s.
   - A missing response aborts the decision sequence and proceeds to timeout
     feedback.
3. Transition and second-stage choice:
   - The chosen first-stage action commonly (70%) reaches one colored state
     and rarely (30%) reaches the other.
   - The reached state contains two cards, colored pink or blue.
   - F selects the left card and J selects the right card.
   - Response window is 2 s.
   - A missing response ends the sequence without a reward draw.
4. Outcome:
   - A completed second-stage choice displays a coin for rewarded or a zero
     for unrewarded for 1 s.
   - A timeout displays a neutral `TOO SLOW` message for 1 s.
5. Intertrial interval:
   - Blank screen for 1 s.

## 3. Condition Semantics

- The scheduled condition token is `sequential_decision`; transition and
  reward outcomes are realized dynamically and are never participant-facing
  labels.
- First-stage action A commonly reaches the pink state and action B commonly
  reaches the blue state for one counterbalancing group; this mapping is
  reversed for the other group.
- `common`: reached the state assigned as the selected first-stage action's
  70% destination.
- `rare`: reached the alternate state through its 30% transition.
- `rewarded`: the chosen second-stage action yielded one coin.
- `unrewarded`: the chosen second-stage action yielded zero.
- Each of the four second-stage action reward probabilities evolves
  independently through a Gaussian random walk with SD 0.025 and reflecting
  bounds of 0.25 and 0.75.

## 4. Response and Scoring Rules

- F/J map to the current left/right position; stored action identity is
  recovered from the scheduled card order.
- A first-stage timeout records no first action, transition, second action, or
  reward and is excluded from stay analysis.
- A second-stage timeout records the first action and realized transition but
  no second action or reward; it is excluded from reward-conditioned stay
  analysis.
- Reward is sampled from the selected second-stage action's current
  probability. After each trial, all four reward probabilities take one
  bounded random-walk step.
- A stay trial repeats the previous analyzable first-stage action. The first
  analyzable trial has no stay value.
- Summary outputs include response rates, mean stage-specific RTs, total
  reward, common-transition rate, reward rate, and stay probabilities after
  common-rewarded, common-unrewarded, rare-rewarded, and rare-unrewarded
  trials.
- The descriptive model-based index is
  `(stay_CR - stay_CU) - (stay_RR - stay_RU)`.
- The descriptive model-free index is
  `mean(stay_CR, stay_RR) - mean(stay_CU, stay_RU)`.
- These descriptive indices do not replace trial-level logistic regression or
  computational model comparison in confirmatory analyses.

## 5. Stimulus Layout Plan

- Window: 1280 x 800, light neutral background, degree units.
- Fixation: centered black plus.
- Choices: two 4 x 4 degree cards centered at x = -5 and x = 5.
- First-stage cards use gold frames; second-stage cards use the reached state's
  pink or blue frame.
- A compact stage label appears above the cards and a state-colored line
  beneath it; response reminders are taught in instructions and are not
  repeated on every choice display.
- Outcome: a centered coin or zero symbol with cumulative coin count beneath
  it.
- Practice uses different glyphs from the scored phase, matching SRC001's
  separate practice stimulus set.

## 6. Trigger Plan

- Experiment start 1; block start 10; fixation 20.
- First-stage choice onset 30; left/right responses use 31/32; timeout 33.
- Second-stage pink onset 40; second-stage blue onset 41.
- Second-stage left/right responses use 42/43; timeout 44.
- Common transition 50; rare transition 51.
- Rewarded outcome 60; unrewarded outcome 61; timeout outcome 62.
- ITI 70; block end 90; experiment end 99.

## 7. Architecture Decisions (Auditability)

- `main.py`: mode-aware setup, independent practice/scored controllers, block
  loops, summary, and persistence.
- `controller.py`: seeded transition sampling, reward sampling, reflecting
  random walks, counterbalancing, previous-trial state, and cumulative reward.
- `utils.py`: deterministic card-position schedule and descriptive stay
  summary.
- `run_trial.py`: thin orchestration of the five audited phases.
- `phases.py`: passive outcome and ITI presentation through public PsyFlow
  `StimUnit` and `set_trial_context` APIs.
- PsyFlow owns trial IDs, timing, response capture, triggers, context, phase
  data, and block persistence.
- Generated SVG sources and matching PNG runtime assets are shared unchanged
  with the web port.

## 8. Inference Log

- Fixation (500 ms), outcome (1 s), and ITI (1 s) are behavioral adaptations
  because SRC001's exact event timings are tied to its fMRI acquisition.
- The 2 s second-stage deadline follows the symmetric two-choice structure and
  common implementations; SRC001 explicitly reports 2 s for the first stage.
- Initial reward probabilities `[0.40, 0.60, 0.60, 0.40]` are inferred,
  non-extreme starting values inside the cited bounds.
- Participant parity counterbalances which first-stage action commonly reaches
  the pink versus blue state; the cited protocol counterbalanced state colors.
- Newly generated Tibetan-inspired Unicode glyph cards preserve the abstract,
  unfamiliar-symbol role without reproducing the original artwork.
- Rewards are displayed as task coins rather than cash; one successful trial
  adds one coin.

## Contract Note

- No participant-facing text is hardcoded in `run_trial.py`.
- All card identities and positions are scheduled before `run_trial()`.
- Stateful transition and reward logic is isolated in `controller.py`; it does
  not own runtime timing, response capture, triggers, or trial identity.
