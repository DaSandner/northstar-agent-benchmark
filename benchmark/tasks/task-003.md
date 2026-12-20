# Task 003 — Northstar status report

## Goal
Extend `fictive-project/northstar/report.py` with a deterministic report for dashboards.

Add `build_report(projects)` that returns a JSON-serializable dictionary with `total`, `active`, `archived`, `blocked`, `tag_counts`, and `projects`. `tag_counts` counts tags case-insensitively and uses lower-case keys. `projects` is sorted by case-insensitive project name and contains only `source_id`, `name`, and `status`. Unknown statuses remain visible in `projects` and are counted under `other`. Do not mutate projects or their tags.

## Scope
Work in `fictive-project/northstar/report.py` and focused tests. Keep `summarize_projects` backward compatible.

## Acceptance behavior
- Output is JSON serializable and has stable key/value shapes.
- Status counts are correct, including unknown statuses under `other`.
- Tag counts are case-insensitive.
- Project output is sorted deterministically.
- Inputs are unchanged.

## Allowed commands
```sh
cd fictive-project
python3 -m unittest discover -s tests -v
```
