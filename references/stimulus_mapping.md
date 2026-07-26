# Stimulus Mapping

## Mapping Table

| Condition | Stage/Phase | Stimulus IDs | Participant-Facing Content | Source Paper ID | Evidence (quote/figure/table) | Implementation Mode | Asset References | Notes |
|---|---|---|---|---|---|---|---|---|
| all | instruction | `instruction` | Stable transitions, drifting rewards, maximize coins, F/J mapping | SRC001 | Participants were taught fixed transition structure and changing reward probabilities without being shown the action-state mapping. | psychopy_builtin | config stimulus | No internal condition labels are shown. |
| all | fixation | `fixation` | Centered plus | SRC001 | Neutral pre-choice display separates trials. | psychopy_builtin | config stimulus | 500 ms, inferred. |
| `sequential_decision` | first-stage choice | `card_left`, `card_right`, `stage1_label` | Two abstract gold cards | SRC001 | The first stage displayed two Tibetan-character options in colored boxes with pseudorandom side assignment. | generated_reference_asset | `assets/cards/stage1_*.png` | Newly generated abstract symbols. |
| `sequential_decision` | pink second-stage choice | `card_left`, `card_right`, `state_pink` | Two abstract pink cards | SRC001, SRC002 | A common or rare transition led to one of two colored second states, each with two actions. | generated_reference_asset | `assets/cards/pink_*.png` | F/J select left/right. |
| `sequential_decision` | blue second-stage choice | `card_left`, `card_right`, `state_blue` | Two abstract blue cards | SRC001, SRC002 | Same two-action structure in the alternate colored state. | generated_reference_asset | `assets/cards/blue_*.png` | F/J select left/right. |
| practice | both choices | dynamic card images | Distinct practice-only abstract symbols | SRC001 | Fifty practice trials used a different set of stimuli. | generated_reference_asset | `assets/cards/practice_*.png` | Same transition and reward rules. |
| completed choice | rewarded outcome | `reward_coin`, `coin_count` | Gold coin and cumulative count | SRC001 | Outcome was a coin on rewarded trials. | generated_reference_asset | `assets/cards/coin.png` | Adds one task coin. |
| completed choice | unrewarded outcome | `unrewarded_zero`, `coin_count` | Zero and cumulative count | SRC001 | Outcome was zero on unrewarded trials. | psychopy_builtin | config stimulus | No coin is added. |
| timeout | outcome | `feedback_timeout` | `TOO SLOW` | SRC001 | A missing first-stage response aborted the trial. | psychopy_builtin | config stimulus | Also used for second-stage timeout. |
| all | iti | `blank` | Blank neutral screen | SRC001 | Separates successive choice sequences. | psychopy_builtin | config stimulus | 1 s, inferred. |
