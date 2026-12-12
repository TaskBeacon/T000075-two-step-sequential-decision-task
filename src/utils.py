from __future__ import annotations

import random
from typing import Any


class TrialPlan(str):
    def __new__(
        cls,
        *,
        practice: bool,
        index_in_block: int,
        global_index: int,
        first_order: tuple[str, str],
        pink_order: tuple[str, str],
        blue_order: tuple[str, str],
    ):
        obj = str.__new__(cls, "sequential_decision")
        obj.practice = bool(practice)
        obj.index_in_block = int(index_in_block)
        obj.global_index = int(global_index)
        obj.first_order = tuple(first_order)
        obj.pink_order = tuple(pink_order)
        obj.blue_order = tuple(blue_order)
        return obj

    @property
    def asset_prefix(self) -> str:
        return "practice_" if self.practice else ""

    def asset_for(self, action: str) -> str:
        return f"assets/cards/{self.asset_prefix}{action}.png"

    def second_order(self, state: str) -> tuple[str, str]:
        if state == "pink":
            return self.pink_order
        if state == "blue":
            return self.blue_order
        raise ValueError(f"unknown second-stage state: {state}")

    def to_dict(self) -> dict[str, Any]:
        return {
            "condition": str(self),
            "condition_id": str(self),
            "is_practice": self.practice,
            "trial_index_in_block": self.index_in_block,
            "global_trial_index": self.global_index,
            "stage1_left_action": self.first_order[0],
            "stage1_right_action": self.first_order[1],
            "pink_left_action": self.pink_order[0],
            "pink_right_action": self.pink_order[1],
            "blue_left_action": self.blue_order[0],
            "blue_right_action": self.blue_order[1],
        }


def counterbalance_group(subject_id: Any, seed: int) -> int:
    digits = "".join(character for character in str(subject_id) if character.isdigit())
    value = int(digits) if digits else int(seed)
    return value % 2


def make_plans(
    count: int,
    *,
    practice: bool,
    seed: int,
    block_index: int,
    global_offset: int = 0,
) -> list[TrialPlan]:
    rng = random.Random(int(seed) + int(block_index) * 1009 + (17 if practice else 71))
    plans = []
    for index in range(int(count)):
        first = ["stage1_a", "stage1_b"]
        pink = ["pink_1", "pink_2"]
        blue = ["blue_1", "blue_2"]
        rng.shuffle(first)
        rng.shuffle(pink)
        rng.shuffle(blue)
        plans.append(
            TrialPlan(
                practice=practice,
                index_in_block=index,
                global_index=global_offset + index,
                first_order=tuple(first),
                pink_order=tuple(pink),
                blue_order=tuple(blue),
            )
        )
    return plans


def summarize(rows: list[dict[str, Any]]) -> dict[str, float | None]:
    scored = [row for row in rows if row.get("is_practice") is False]

    def mean(field: str, items: list[dict[str, Any]]) -> float | None:
        values = [
            float(row[field])
            for row in items
            if row.get(field) not in (None, "")
        ]
        return sum(values) / len(values) if values else None

    completed = [row for row in scored if row.get("rewarded") in (True, False)]
    transitions = [row for row in scored if row.get("transition_type") in {"common", "rare"}]
    stay_cells: dict[str, float | None] = {}
    for transition_code, transition_type in (("C", "common"), ("R", "rare")):
        for reward_code, rewarded in (("R", True), ("U", False)):
            cell_rows = [
                row
                for row in completed
                if row.get("previous_transition_type") == transition_type
                and row.get("previous_rewarded") is rewarded
                and row.get("stay") in (True, False)
            ]
            stay_cells[f"stay_{transition_code}{reward_code}"] = (
                sum(bool(row["stay"]) for row in cell_rows) / len(cell_rows)
                if cell_rows
                else None
            )

    cr, cu = stay_cells["stay_CR"], stay_cells["stay_CU"]
    rr, ru = stay_cells["stay_RR"], stay_cells["stay_RU"]
    full = None not in (cr, cu, rr, ru)
    return {
        "stage1_response_rate": (
            sum(not bool(row.get("stage1_timeout")) for row in scored) / len(scored)
            if scored
            else None
        ),
        "stage2_completion_rate": len(completed) / len(scored) if scored else None,
        "common_transition_rate": (
            sum(row.get("transition_type") == "common" for row in transitions)
            / len(transitions)
            if transitions
            else None
        ),
        "reward_rate": (
            sum(bool(row.get("rewarded")) for row in completed) / len(completed)
            if completed
            else None
        ),
        "stage1_rt": mean("stage1_rt", scored),
        "stage2_rt": mean("stage2_rt", completed),
        "total_reward": float(sum(bool(row.get("rewarded")) for row in completed)),
        **stay_cells,
        "model_based_index": (cr - cu) - (rr - ru) if full else None,
        "model_free_index": ((cr + rr) / 2.0) - ((cu + ru) / 2.0) if full else None,
    }
