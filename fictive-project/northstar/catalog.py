from dataclasses import dataclass, field

@dataclass
class Project:
    source_id: str
    name: str
    status: str = "active"
    tags: list[str] = field(default_factory=list)
    local_note: str = ""

class ProjectCatalog:
    def __init__(self, projects=None):
        self.projects = list(projects or [])

    def by_id(self, source_id):
        return next((p for p in self.projects if p.source_id == source_id), None)

    def add(self, project):
        if self.by_id(project.source_id) is None:
            self.projects.append(project)
