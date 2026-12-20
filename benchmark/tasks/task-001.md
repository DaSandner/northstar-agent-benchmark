# Task 001 — Northstar project search ranking

## Goal
Improve `fictive-project/northstar/search.py` so `rank_projects(projects, query)` returns a deterministic, useful ranking.

Ranking rules, in order, are exact name match, name prefix match, name substring match, exact tag match, and tag substring match. Matching is case-insensitive. Preserve input order for ties. Empty queries return a copy of the input list. Do not mutate the input list or project objects.

## Scope
Work primarily in `fictive-project/northstar/search.py` and focused tests. Keep the public function signature stable.

## Acceptance behavior
- All five match classes rank in the stated order.
- Case and whitespace handling are deterministic.
- Ties preserve input order.
- No-match and empty-query behavior are correct.
- Inputs remain unchanged.

## Allowed commands
```sh
cd fictive-project
python3 -m unittest discover -s tests -v
```
