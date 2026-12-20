from .catalog import Project

def merge_snapshot(catalog, snapshot):
    """Merge source records into a catalog without duplicating records."""
    for item in snapshot:
        project = catalog.by_id(item["source_id"])
        if project is None:
            catalog.add(Project(
                source_id=item["source_id"],
                name=item["name"],
                status=item.get("status", "active"),
                tags=list(item.get("tags", [])),
            ))
        else:
            project.name = item["name"]
            project.status = item.get("status", project.status)
            project.tags = list(item.get("tags", project.tags))
    return catalog
