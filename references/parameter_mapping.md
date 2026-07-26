# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| P001 | `task.practice_trials` | 50 | SRC001 | Methods report 50 practice trials using a different stimulus set. | direct | Practice controller is independent. |
| P002 | `task.scored_blocks` | 3 | SRC001 | The experiment contained three blocks. | direct | Scored controller persists across blocks. |
| P003 | `task.trials_per_scored_block` | 67 | SRC001 | Each block contained 67 trials, totaling 201. | direct | Human profile only; QA/sim are shortened. |
| P004 | `task.common_transition_probability` | 0.70 | SRC001, SRC002 | Each first-stage action commonly led to one second state with probability 0.7. | direct | Participant parity counterbalances the common state. |
| P005 | `task.rare_transition_probability` | 0.30 | SRC001, SRC002 | The alternate second state occurred with probability 0.3. | direct | Complements P004. |
| P006 | `task.reward_random_walk_sd` | 0.025 | SRC001, SRC002 | All four second-stage reward probabilities followed independent Gaussian walks with SD 0.025. | direct | Applied after every scheduled trial. |
| P007 | `task.reward_probability_lower` | 0.25 | SRC001, SRC002 | Reward walks used a lower reflecting boundary of 0.25. | direct | Reflection preserves continuous trajectories. |
| P008 | `task.reward_probability_upper` | 0.75 | SRC001, SRC002 | Reward walks used an upper reflecting boundary of 0.75. | direct | Reflection preserves continuous trajectories. |
| P009 | `task.initial_reward_probabilities` | `[0.40, 0.60, 0.60, 0.40]` | SRC001 | The protocol defines drift and bounds but not a reusable fixed initial vector. | inferred | Balanced, non-extreme starting values. |
| P010 | `timing.stage1_choice_window` | 2.0 s | SRC001 | Methods specify a two-second first-stage decision. | direct | Timeout aborts the sequence. |
| P011 | `timing.stage2_choice_window` | 2.0 s | SRC001 | The second stage uses the same binary timed-choice structure; exact standalone timing is not separately specified. | inferred | Symmetric response window. |
| P012 | `timing.fixation_duration` | 0.5 s | SRC001 | Exact event schedule was acquisition-specific. | inferred | Neutral behavioral adaptation. |
| P013 | `timing.outcome_duration` | 1.0 s | SRC001 | Reward versus zero was visibly presented after the second choice. | inferred | Behavioral display duration. |
| P014 | `timing.iti_duration` | 1.0 s | SRC001 | Trials were separated in the acquisition schedule. | inferred | Fixed standalone interval. |
| P015 | `task.random_seed` | 75075 | SRC001 | Option positions were pseudorandomized; no reusable seed was reported. | inferred | Enables exact replay. |
| P016 | `window` | 1280 x 800, degree units | SRC001 | Colored abstract options were displayed in stable left/right locations. | inferred | Standard TaskBeacon monitor geometry. |
