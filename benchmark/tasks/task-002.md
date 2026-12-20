# Task 002 — Northstar snapshot merge

## Goal
Harden `fictive-project/northstar/sync.py` so `merge_snapshot` is idempotent and preserves local user-owned data.

Records are identified by `source_id`. A new source record is added once. A repeated snapshot must not duplicate it. Source-owned fields (`name`, `status`, and `tags`) may update. The local-only `local_note` field must survive every merge. Invalid records without a non-empty `source_id` or `name` must be skipped and reported through a new return/reporting mechanism that keeps the existing catalog return usable.

## Scope
Work in `fictive-project/northstar/sync.py`, `catalog.py`, and focused tests. Keep `merge_snapshot(catalog, snapshot)` callable by existing users.

## Acceptance behavior
- Repeated snapshots produce stable cardinalities.
- New records are added once.
- Local notes survive source updates.
- Invalid records do not enter the catalog.
- Callers can inspect skipped-record reasons without losing the catalog result.
- Existing smoke tests remain green.

## Allowed commands
```sh
cd fictive-project
python3 -m unittest discover -s tests -v
```
