def rank_projects(projects, query):
    """Return projects matching query. The benchmark task will define ranking semantics."""
    query = query.strip().lower()
    if not query:
        return list(projects)
    return [p for p in projects if query in p.name.lower() or any(query in t.lower() for t in p.tags)]
