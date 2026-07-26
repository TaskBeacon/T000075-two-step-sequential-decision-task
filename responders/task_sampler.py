from __future__ import annotations

from psyflow.sim.contracts import Action


class TaskSamplerResponder:
    def __init__(self, left_bias=0.5, rt_s=0.12):
        self.left_bias = float(left_bias)
        self.rt_s = float(rt_s)
        self.rng = None

    def start_session(self, session, rng):
        self.rng = rng

    def on_feedback(self, feedback):
        pass

    def end_session(self):
        pass

    def act(self, observation):
        keys = [str(key) for key in (observation.valid_keys or [])]
        if not keys:
            return Action(key=None, rt_s=None)
        if "space" in keys and len(keys) == 1:
            return Action(key="space", rt_s=0.02)
        draw = self.rng.random() if self.rng else 0.0
        key = keys[0] if draw < self.left_bias else keys[-1]
        return Action(key=key, rt_s=self.rt_s)
