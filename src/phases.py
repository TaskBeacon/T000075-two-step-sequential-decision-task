from __future__ import annotations

from psyflow import StimUnit, set_trial_context


def set_context(
    unit,
    *,
    trial_id,
    block_id,
    plan,
    phase,
    deadline,
    keys,
    stim_id,
    extra=None,
):
    set_trial_context(
        unit,
        trial_id=trial_id,
        phase=phase,
        deadline_s=deadline,
        valid_keys=keys,
        block_id=block_id,
        condition_id=str(plan),
        task_factors={**plan.to_dict(), "stage": phase, **(extra or {})},
        stim_id=stim_id,
    )


def show_outcome(
    *,
    win,
    kb,
    settings,
    stim_bank,
    trigger_runtime,
    trial_id,
    block_id,
    plan,
    data,
    outcome_name,
    total_reward,
):
    duration = float(settings.outcome_duration)
    outcome = StimUnit("outcome", win, kb, runtime=trigger_runtime)
    if outcome_name == "rewarded":
        outcome.add_stim(stim_bank.get("reward_coin"))
        outcome.add_stim(stim_bank.get_and_format("coin_count", total_reward=total_reward))
    elif outcome_name == "unrewarded":
        outcome.add_stim(stim_bank.get("unrewarded_zero"))
        outcome.add_stim(stim_bank.get_and_format("coin_count", total_reward=total_reward))
    else:
        outcome.add_stim(stim_bank.get("feedback_timeout"))
    set_context(
        outcome,
        trial_id=trial_id,
        block_id=block_id,
        plan=plan,
        phase="outcome",
        deadline=duration,
        keys=[],
        stim_id=outcome_name,
        extra={"outcome": outcome_name},
    )
    outcome.show(
        duration=duration,
        onset_trigger=settings.triggers.get(f"outcome_{outcome_name}"),
    ).to_dict(data)


def show_iti(
    *,
    win,
    kb,
    settings,
    stim_bank,
    trigger_runtime,
    trial_id,
    block_id,
    plan,
    data,
):
    duration = float(settings.iti_duration)
    iti = StimUnit("iti", win, kb, runtime=trigger_runtime).add_stim(
        stim_bank.get("blank")
    )
    set_context(
        iti,
        trial_id=trial_id,
        block_id=block_id,
        plan=plan,
        phase="iti",
        deadline=duration,
        keys=[],
        stim_id="blank",
    )
    iti.show(
        duration=duration,
        onset_trigger=settings.triggers.get("iti"),
    ).to_dict(data)
