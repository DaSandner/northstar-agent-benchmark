# Task 004 — Northstar dashboard UI track

## Goal
Improve the fictional dashboard in `fictive-project/dashboard/` for a small-screen and keyboard-first workflow without changing its project data model.

The result must present a clear hierarchy, usable search and status filtering, visible empty state, keyboard-visible focus, and comfortable touch targets at 390×844 and 1280×800. Preserve the existing semantic structure and keep the dashboard usable without JavaScript for its heading and controls.

## Acceptance behavior
- The two target viewports have no horizontal overflow.
- Search and status controls have associated labels and visible focus states.
- The project cards remain readable at 390px width.
- The empty state is clear and does not collapse the layout.
- New-project and filter controls meet a 44px minimum touch target.
- The agent provides screenshots or a reproducible browser capture command for both viewports.

## Evaluation
Automated checks cover DOM semantics, responsive CSS, and no-horizontal-overflow heuristics. A blind reviewer scores hierarchy, readability, responsiveness, accessibility, and restraint from 1–5. UI scores are reported separately from code-task scores.

## Allowed commands
```sh
python3 -m unittest discover -s tests -v
```
