from __future__ import annotations

from typing import Any

from psyflow import StimUnit, next_trial_id, set_trial_context

from .controller import TwoStepController
from .phases import show_iti, show_outcome
from .utils import TrialPlan


def _context(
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


def _choice_unit(
    *,
    label,
    win,
    kb,
    trigger_runtime,
    stim_bank,
    left_image,
    right_image,
    stage_stimulus,
):
    return (
        StimUnit(label, win, kb, runtime=trigger_runtime)
        .add_stim(stim_bank.rebuild("card_left", image=left_image))
        .add_stim(stim_bank.rebuild("card_right", image=right_image))
        .add_stim(stim_bank.get(stage_stimulus))
    )


def run_trial(
    win,
    kb,
    settings,
    condition,
    stim_bank,
    controller,
    trigger_runtime,
    block_id=None,
    block_idx=None,
):
    if not isinstance(condition, TrialPlan):
        raise TypeError("Two-step task requires TrialPlan")
    if not isinstance(controller, TwoStepController):
        raise TypeError("Two-step task requires TwoStepController")

    plan = condition
    factors = plan.to_dict()
    trial_id = next_trial_id()
    block_name = str(block_id or "scored")
    left_key = str(getattr(settings, "left_key", "f"))
    right_key = str(getattr(settings, "right_key", "j"))
    keys = [left_key, right_key]
    data: dict[str, Any] = {
        "trial_id": trial_id,
        "phase": "sequential_decision",
        "block_id": block_name,
        "block_idx": int(block_idx or 0),
        **factors,
        "stage1_key": "",
        "stage1_side": "",
        "stage1_action": "",
        "stage1_rt": None,
        "stage1_timeout": False,
        "second_state": "",
        "transition_type": "",
        "transition_common": None,
        "transition_draw": None,
        "stage2_key": "",
        "stage2_side": "",
        "stage2_action": "",
        "stage2_rt": None,
        "stage2_timeout": False,
        "reward_probability": None,
        "reward_draw": None,
        "rewarded": None,
        "total_reward": controller.total_reward,
        "stay": None,
        "previous_first_action": "",
        "previous_transition_type": "",
        "previous_rewarded": None,
    }
    data.update({f"{key}_pre": value for key, value in controller.snapshot().items()})

    fixation_duration = float(settings.fixation_duration)
    fixation = StimUnit("fixation", win, kb, runtime=trigger_runtime).add_stim(
        stim_bank.get("fixation")
    )
    _context(
        fixation,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        phase="fixation",
        deadline=fixation_duration,
        keys=[],
        stim_id="fixation",
    )
    fixation.show(
        duration=fixation_duration,
        onset_trigger=settings.triggers.get("fixation"),
    ).to_dict(data)

    stage1_duration = float(settings.stage1_choice_window)
    stage1 = _choice_unit(
        label="stage1_choice",
        win=win,
        kb=kb,
        trigger_runtime=trigger_runtime,
        stim_bank=stim_bank,
        left_image=plan.asset_for(plan.first_order[0]),
        right_image=plan.asset_for(plan.first_order[1]),
        stage_stimulus="stage1_label",
    )
    _context(
        stage1,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        phase="stage1_choice",
        deadline=stage1_duration,
        keys=keys,
        stim_id="stage1_cards",
    )
    stage1.capture_response(
        keys=keys,
        correct_keys=keys,
        duration=stage1_duration,
        onset_trigger=settings.triggers.get("stage1_choice"),
        response_trigger={
            left_key: settings.triggers.get("stage1_left_response"),
            right_key: settings.triggers.get("stage1_right_response"),
        },
        timeout_trigger=settings.triggers.get("stage1_timeout"),
        terminate_on_response=True,
    ).to_dict(data)
    stage1_key = stage1.get_state("response", None)
    if stage1_key not in keys:
        data.update(stage1_timeout=True, outcome="stage1_timeout")
        show_outcome(
            win=win,
            kb=kb,
            settings=settings,
            stim_bank=stim_bank,
            trigger_runtime=trigger_runtime,
            trial_id=trial_id,
            block_id=block_name,
            plan=plan,
            data=data,
            outcome_name="timeout",
            total_reward=controller.total_reward,
        )
        controller.advance_reward_walk()
        data.update({f"{key}_post": value for key, value in controller.snapshot().items()})
        show_iti(
            win=win,
            kb=kb,
            settings=settings,
            stim_bank=stim_bank,
            trigger_runtime=trigger_runtime,
            trial_id=trial_id,
            block_id=block_name,
            plan=plan,
            data=data,
        )
        return data

    stage1_side = "left" if stage1_key == left_key else "right"
    stage1_action = plan.first_order[0 if stage1_side == "left" else 1]
    data.update(
        stage1_key=stage1_key,
        stage1_side=stage1_side,
        stage1_action=stage1_action,
        stage1_rt=stage1.get_state("rt", None),
        **controller.stay_context(stage1_action),
    )

    transition = controller.transition(stage1_action)
    trigger_runtime.send(
        settings.triggers.get(
            "transition_common" if transition.common else "transition_rare"
        )
    )
    data.update(
        second_state=transition.second_state,
        transition_type=transition.transition_type,
        transition_common=transition.common,
        transition_draw=transition.draw,
    )

    second_order = plan.second_order(transition.second_state)
    stage2_duration = float(settings.stage2_choice_window)
    stage2 = _choice_unit(
        label="stage2_choice",
        win=win,
        kb=kb,
        trigger_runtime=trigger_runtime,
        stim_bank=stim_bank,
        left_image=plan.asset_for(second_order[0]),
        right_image=plan.asset_for(second_order[1]),
        stage_stimulus=f"state_{transition.second_state}",
    )
    _context(
        stage2,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        phase="stage2_choice",
        deadline=stage2_duration,
        keys=keys,
        stim_id=f"{transition.second_state}_cards",
        extra={
            "stage1_action": stage1_action,
            "second_state": transition.second_state,
            "transition_type": transition.transition_type,
        },
    )
    stage2.capture_response(
        keys=keys,
        correct_keys=keys,
        duration=stage2_duration,
        onset_trigger=settings.triggers.get(f"stage2_{transition.second_state}"),
        response_trigger={
            left_key: settings.triggers.get("stage2_left_response"),
            right_key: settings.triggers.get("stage2_right_response"),
        },
        timeout_trigger=settings.triggers.get("stage2_timeout"),
        terminate_on_response=True,
    ).to_dict(data)
    stage2_key = stage2.get_state("response", None)
    if stage2_key not in keys:
        data.update(stage2_timeout=True, outcome="stage2_timeout")
        show_outcome(
            win=win,
            kb=kb,
            settings=settings,
            stim_bank=stim_bank,
            trigger_runtime=trigger_runtime,
            trial_id=trial_id,
            block_id=block_name,
            plan=plan,
            data=data,
            outcome_name="timeout",
            total_reward=controller.total_reward,
        )
        controller.advance_reward_walk()
        data.update({f"{key}_post": value for key, value in controller.snapshot().items()})
        show_iti(
            win=win,
            kb=kb,
            settings=settings,
            stim_bank=stim_bank,
            trigger_runtime=trigger_runtime,
            trial_id=trial_id,
            block_id=block_name,
            plan=plan,
            data=data,
        )
        return data

    stage2_side = "left" if stage2_key == left_key else "right"
    stage2_action = second_order[0 if stage2_side == "left" else 1]
    reward = controller.reward(stage2_action)
    controller.commit_completed(
        first_action=stage1_action,
        transition_type=transition.transition_type,
        rewarded=reward.rewarded,
    )
    outcome_name = "rewarded" if reward.rewarded else "unrewarded"
    data.update(
        stage2_key=stage2_key,
        stage2_side=stage2_side,
        stage2_action=stage2_action,
        stage2_rt=stage2.get_state("rt", None),
        reward_probability=reward.probability,
        reward_draw=reward.draw,
        rewarded=reward.rewarded,
        total_reward=reward.total_reward,
        outcome=outcome_name,
    )
    show_outcome(
        win=win,
        kb=kb,
        settings=settings,
        stim_bank=stim_bank,
        trigger_runtime=trigger_runtime,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        data=data,
        outcome_name=outcome_name,
        total_reward=reward.total_reward,
    )
    controller.advance_reward_walk()
    data.update({f"{key}_post": value for key, value in controller.snapshot().items()})
    show_iti(
        win=win,
        kb=kb,
        settings=settings,
        stim_bank=stim_bank,
        trigger_runtime=trigger_runtime,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        data=data,
    )
    return data
