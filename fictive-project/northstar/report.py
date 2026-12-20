def summarize_projects(projects):
    counts = {}
    for project in projects:
        counts[project.status] = counts.get(project.status, 0) + 1
    return {"total": len(projects), "by_status": counts}
