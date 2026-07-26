# Task Plot Prompt

```text
Use case: infographic-diagram
Asset type: TaskBeacon task flow diagram
Primary request: Create a clean, publication-ready task flow diagram as a timeline collection for the behavioral task described below.

Task: Two-Step Sequential Decision Task
Construct: model-based / model-free reinforcement learning
Rows/conditions:
- Completed trial: first choice, state transition, second choice, and coin-or-zero outcome.
- Timeout branch: a missed response at either choice ends with neutral TOO SLOW feedback.

Timeline phases:
- Completed trial: Fixation (500 ms; no response; centered +) -> First choice (2 s max; F/J; exactly two pale-gold square cards with dark-gold frames and distinct dark geometric symbols, with FIRST CHOICE above) -> Colored state (2 s max; F/J; exactly two pale-pink magenta-framed cards or exactly two pale-blue blue-framed cards, with PINK STATE / BLUE STATE above; annotate the connecting arrow 70% common / 30% rare) -> Outcome (1 s; no response; either one centered gold coin or one large gray 0, not both) -> ITI (1 s; blank light-neutral screen).
- Timeout branch: Fixation (500 ms; no response; centered +) -> Timed choice (2 s max; F/J; either the two gold first-choice cards or the two pink/blue second-state cards) -> Timeout (1 s; no response; centered TOO SLOW) -> ITI (1 s; blank light-neutral screen).

Visual requirements:
- White background, landscape orientation, crisp dark text, restrained condition accent colors.
- One horizontal row per condition or representative trial type.
- Each row contains 3-7 participant-screen snapshots connected by a subtle arrow.
- Each screen snapshot shows the visible stimulus or feedback, not internal variable names.
- Use gray participant-screen boxes, thin black arrows, consistent row spacing, and subtle row separators.
- Place timing labels under each screen in compact text.
- Place condition labels at the left of each row.
- Use short labels only; avoid paragraphs inside the image.
- Make all text legible at normal document preview size.
- Leave a clean blank header band across the top 15-18% of the image. This band is reserved for a fixed title, `Construct: ...` subtitle, and TaskBeacon logo lockup that will be added after generation.

Accuracy constraints:
- Do not invent phases, stimuli, condition names, keys, rewards, or timings.
- Do not add people, lab equipment, decorative scenes, logos, or unrelated icons.
- Do not draw the task title, construct subtitle, any logo, watermark, brand mark, or `TaskBeacon` text inside the generated image.
- Draw only the timeline content below the blank header band.
- If a detail is unknown, omit it rather than guessing.
- Preserve these exact terms where used: Completed trial, Timeout branch, Fixation, First choice, Colored state, Outcome, Timeout, ITI, FIRST CHOICE, PINK STATE, BLUE STATE, TOO SLOW, F/J, 500 ms, 2 s max, 1 s, 70% common / 30% rare, +, 0.

Style:
TaskBeacon scientific infographic style: clean vector-like raster image, organized spacing, gray screen boxes, restrained color accents, and a blank header-safe area.
```
