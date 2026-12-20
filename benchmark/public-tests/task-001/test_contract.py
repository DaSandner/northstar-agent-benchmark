import sys
sys.path.insert(0, 'fictive-project')
from northstar import Project, rank_projects
items = [Project('1', 'Alpha Road', tags=['roadmap']), Project('2', 'Beta', tags=['alpha'])]
out = rank_projects(items, 'alpha')
assert [p.source_id for p in out] == ['1', '2']
