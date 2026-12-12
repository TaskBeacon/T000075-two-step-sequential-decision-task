import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from controller import TwoStepController
from utils import make_plans, summarize


def test_seeded_sequence():
    c = TwoStepController(seed=75175, mapping_swapped=True)
    first = make_plans(1, practice=False, seed=75075, block_index=0)[0]
    assert first.first_order[0] == "stage1_b"
    transition = c.transition(first.first_order[0])
    assert transition.common and transition.second_state == "pink"
    reward = c.reward(first.second_order(transition.second_state)[1])
    assert reward.action == "pink_1" and not reward.rewarded
    c.advance_reward_walk()
    assert c.snapshot()["reward_probability_blue_1"] == pytest.approx(.6351973453271146)
    for _ in range(1000):
        c.advance_reward_walk()
        assert all(.25 <= prob <= .75 for prob in c.snapshot().values())
    with pytest.raises(ValueError):
        TwoStepController(seed=42, reward_walk_sd=-1)


def test_stay():
    a = dict(is_practice=False, previous_transition_type="common", previous_rewarded=True,
             rewarded=True, stay=True, stage1_rt=.42)
    rows = [a, dict(a, rewarded=None, stay=False), dict(a, is_practice=True, stay=False)]
    result = summarize(rows)
    assert result["stay_CR"] == 1 and result["model_based_index"] is None
    assert result["stage2_completion_rate"] == .5
    rows += [dict(a, previous_rewarded=False, stay=False),
             dict(a, previous_transition_type="rare", stay=False),
             dict(a, previous_transition_type="rare", previous_rewarded=False)]
    assert summarize(rows)["model_based_index"] == 2
    assert summarize(rows)["model_free_index"] == 0
