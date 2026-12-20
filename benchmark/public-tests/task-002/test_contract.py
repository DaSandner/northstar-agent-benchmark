import sys
sys.path.insert(0, 'fictive-project')
from northstar import ProjectCatalog, merge_snapshot
c = ProjectCatalog()
merge_snapshot(c, [{'source_id': '1', 'name': 'Alpha'}])
merge_snapshot(c, [{'source_id': '1', 'name': 'Alpha'}])
assert len(c.projects) == 1
