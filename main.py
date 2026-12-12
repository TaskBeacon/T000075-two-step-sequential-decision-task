from __future__ import annotations

from contextlib import nullcontext
from functools import partial
from pathlib import Path

import pandas as pd
from psychopy import core
from psyflow import (
    BlockUnit,
    StimBank,
    StimUnit,
    SubInfo,
    TaskSettings,
    context_from_config,
    initialize_exp,
    initialize_triggers,
    load_config,
    parse_task_run_options,
    runtime_context,
)

from src import (
    TwoStepController,
    counterbalance_group,
    make_plans,
    run_trial,
    summarize,
)

MODES = ("human", "qa", "sim")
DEFAULT_CONFIG_BY_MODE = {
    "human": "config/config.yaml",
    "qa": "config/config_qa.yaml",
    "sim": "config/config_scripted_sim.yaml",
}


def _controller(settings, *, seed, mapping_swapped):
    if abs(float(settings.common_transition_probability) + float(settings.rare_transition_probability) - 1) > 1e-9:
        raise ValueError("Transition probabilities must sum to one")
    return TwoStepController(
        seed=seed,
        mapping_swapped=mapping_swapped,
        common_probability=float(settings.common_transition_probability),
        reward_walk_sd=float(settings.reward_random_walk_sd),
        reward_lower=float(settings.reward_probability_lower),
        reward_upper=float(settings.reward_probability_upper),
        initial_probabilities=tuple(
            float(value) for value in settings.initial_reward_probabilities
        ),
    )


def _run_block(
    *,
    name,
    index,
    plans,
    settings,
    win,
    kb,
    bank,
    triggers,
    controller,
    sink,
):
    (
        BlockUnit(
            block_id=name,
            block_idx=index,
            settings=settings,
            window=win,
            keyboard=kb,
        )
        .add_condition(plans)
        .on_start(lambda _: triggers.send(settings.triggers.get("block_start")))
        .on_end(lambda _: triggers.send(settings.triggers.get("block_end")))
        .run_trial(
            partial(
                run_trial,
                stim_bank=bank,
                controller=controller,
                trigger_runtime=triggers,
                block_id=name,
                block_idx=index,
            )
        )
        .to_dict(sink)
    )


def run(options):
    root = Path(__file__).resolve().parent
    config = load_config(str(options.config_path))
    output_dir, scope, context = None, nullcontext(), None
    if options.mode in ("qa", "sim"):
        context = context_from_config(task_dir=root, config=config, mode=options.mode)
        output_dir, scope = context.output_dir, runtime_context(context)

    with scope:
        if options.mode == "qa":
            subject = {"subject_id": "qa"}
        elif options.mode == "sim":
            subject = {"subject_id": str(context.session.participant_id or "sim")}
        else:
            subject = SubInfo(config["subform_config"]).collect()

        settings = TaskSettings.from_dict(config["task_config"])
        settings.add_subinfo(subject)
        settings.run_mode = options.mode
        if output_dir is not None:
            settings.save_path = str(output_dir)
            prefix = options.mode
            output_dir.mkdir(parents=True, exist_ok=True)
            settings.res_file = str(output_dir / f"{prefix}_trace.csv")
            settings.log_file = str(output_dir / f"{prefix}_psychopy.log")
            settings.json_file = str(output_dir / f"{prefix}_settings.json")

        settings.triggers = config["trigger_config"]
        triggers = (
            initialize_triggers(mock=True)
            if options.mode in ("qa", "sim")
            else initialize_triggers(config)
        )
        win, kb = initialize_exp(settings)
        bank = StimBank(win, config["stim_config"]).preload_all()
        settings.save_to_json()
        triggers.send(settings.triggers.get("experiment_start"))

        StimUnit("instruction", win, kb, runtime=triggers).add_stim(
            bank.get("instruction")
        ).wait_and_continue()

        seed = int(settings.random_seed)
        mapping_group = counterbalance_group(subject.get("subject_id"), seed)
        practice_controller = _controller(
            settings, seed=seed + 1, mapping_swapped=bool(mapping_group)
        )
        practice_rows = []
        _run_block(
            name="practice",
            index=-1,
            plans=make_plans(
                int(settings.practice_trials),
                practice=True,
                seed=seed,
                block_index=-1,
            ),
            settings=settings,
            win=win,
            kb=kb,
            bank=bank,
            triggers=triggers,
            controller=practice_controller,
            sink=practice_rows,
        )

        StimUnit("practice_summary", win, kb, runtime=triggers).add_stim(
            bank.get("practice_summary")
        ).wait_and_continue()

        scored_controller = _controller(
            settings, seed=seed + 100, mapping_swapped=bool(mapping_group)
        )
        scored_rows = []
        trials_per_block = int(settings.trials_per_scored_block)
        scored_blocks = int(settings.scored_blocks)
        for block_index in range(scored_blocks):
            _run_block(
                name=f"scored_{block_index + 1}",
                index=block_index,
                plans=make_plans(
                    trials_per_block,
                    practice=False,
                    seed=seed,
                    block_index=block_index,
                    global_offset=block_index * trials_per_block,
                ),
                settings=settings,
                win=win,
                kb=kb,
                bank=bank,
                triggers=triggers,
                controller=scored_controller,
                sink=scored_rows,
            )
            if block_index < scored_blocks - 1:
                StimUnit("block_break", win, kb, runtime=triggers).add_stim(
                    bank.get_and_format(
                        "block_break",
                        block_num=block_index + 1,
                        total_blocks=scored_blocks,
                        total_reward=scored_controller.total_reward,
                    )
                ).wait_and_continue()

        results = summarize(scored_rows)

        def percent(value):
            return "N/A" if value is None else f"{value:.1%}"

        StimUnit("good_bye", win, kb, runtime=triggers).add_stim(
            bank.get_and_format(
                "good_bye",
                total_reward=int(results["total_reward"]),
                reward_rate=percent(results["reward_rate"]),
                common_rate=percent(results["common_transition_rate"]),
                stage1_response=f"{results['stage1_response_rate']:.1%}",
                stage2_completion=f"{results['stage2_completion_rate']:.1%}",
            )
        ).wait_and_continue(terminate=True)

        triggers.send(settings.triggers.get("experiment_end"))
        pd.DataFrame(practice_rows + scored_rows).to_csv(
            settings.res_file, index=False
        )
        triggers.close()
        core.quit()


def main():
    run(
        parse_task_run_options(
            task_root=Path(__file__).resolve().parent,
            description="Run classic two-step sequential decision task",
            default_config_by_mode=DEFAULT_CONFIG_BY_MODE,
            modes=MODES,
        )
    )


if __name__ == "__main__":
    main()
