from __future__ import annotations

import random
import math
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class TransitionResult:
    second_state: str
    transition_type: str
    common: bool
    draw: float


@dataclass(frozen=True)
class RewardResult:
    action: str
    probability: float
    rewarded: bool
    draw: float
    total_reward: int


class TwoStepController:
    ACTIONS = ("pink_1", "pink_2", "blue_1", "blue_2")

    def __init__(
        self,
        *,
        seed: int,
        mapping_swapped: bool = False,
        common_probability: float = 0.7,
        reward_walk_sd: float = 0.025,
        reward_lower: float = 0.25,
        reward_upper: float = 0.75,
        initial_probabilities: tuple[float, float, float, float] = (
            0.40,
            0.60,
            0.60,
            0.40,
        ),
    ):
        if not 0.5 < common_probability < 1.0:
            raise ValueError("common_probability must be between 0.5 and 1")
        if not 0.0 < reward_lower < reward_upper < 1.0:
            raise ValueError("reward bounds must lie inside (0, 1)")
        if len(initial_probabilities) != len(self.ACTIONS):
            raise ValueError("four initial reward probabilities are required")
        if any(not reward_lower <= value <= reward_upper for value in initial_probabilities):
            raise ValueError("initial reward probabilities must lie within bounds")

        if not math.isfinite(reward_walk_sd) or reward_walk_sd < 0:
            raise ValueError("Expected finite nonnegative reward walk SD")
        self.rng = random.Random(int(seed))
        self.mapping_swapped = bool(mapping_swapped)
        self.common_probability = float(common_probability)
        self.reward_walk_sd = float(reward_walk_sd)
        self.reward_lower = float(reward_lower)
        self.reward_upper = float(reward_upper)
        self.reward_probabilities = dict(zip(self.ACTIONS, initial_probabilities))
        self.total_reward = 0
        self.previous_completed: dict[str, Any] | None = None

    def common_state_for(self, first_action: str) -> str:
        if first_action not in {"stage1_a", "stage1_b"}:
            raise ValueError(f"unknown first-stage action: {first_action}")
        a_state = "blue" if self.mapping_swapped else "pink"
        if first_action == "stage1_a":
            return a_state
        return "pink" if a_state == "blue" else "blue"

    def transition(self, first_action: str) -> TransitionResult:
        draw = self.rng.random()
        common = draw < self.common_probability
        common_state = self.common_state_for(first_action)
        second_state = common_state if common else ("blue" if common_state == "pink" else "pink")
        return TransitionResult(
            second_state=second_state,
            transition_type="common" if common else "rare",
            common=common,
            draw=draw,
        )

    def stay_context(self, first_action: str) -> dict[str, Any]:
        previous = self.previous_completed
        if previous is None:
            return {
                "stay": None,
                "previous_first_action": "",
                "previous_transition_type": "",
                "previous_rewarded": None,
            }
        return {
            "stay": first_action == previous["first_action"],
            "previous_first_action": previous["first_action"],
            "previous_transition_type": previous["transition_type"],
            "previous_rewarded": previous["rewarded"],
        }

    def reward(self, second_action: str) -> RewardResult:
        if second_action not in self.reward_probabilities:
            raise ValueError(f"unknown second-stage action: {second_action}")
        probability = float(self.reward_probabilities[second_action])
        draw = self.rng.random()
        rewarded = draw < probability
        if rewarded:
            self.total_reward += 1
        return RewardResult(
            action=second_action,
            probability=probability,
            rewarded=rewarded,
            draw=draw,
            total_reward=self.total_reward,
        )

    def commit_completed(
        self,
        *,
        first_action: str,
        transition_type: str,
        rewarded: bool,
    ) -> None:
        if transition_type not in {"common", "rare"}:
            raise ValueError(f"unknown transition type: {transition_type}")
        self.previous_completed = {
            "first_action": first_action,
            "transition_type": transition_type,
            "rewarded": bool(rewarded),
        }

    def advance_reward_walk(self) -> None:
        for action in self.ACTIONS:
            proposed = self.reward_probabilities[action] + self.rng.gauss(
                0.0, self.reward_walk_sd
            )
            self.reward_probabilities[action] = self._reflect(proposed)

    def snapshot(self) -> dict[str, float]:
        return {
            f"reward_probability_{action}": float(self.reward_probabilities[action])
            for action in self.ACTIONS
        }

    def _reflect(self, value: float) -> float:
        reflected = float(value)
        while reflected < self.reward_lower or reflected > self.reward_upper:
            if reflected < self.reward_lower:
                reflected = self.reward_lower + (self.reward_lower - reflected)
            if reflected > self.reward_upper:
                reflected = self.reward_upper - (reflected - self.reward_upper)
        return reflected
