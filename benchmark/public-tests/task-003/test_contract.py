import sys
sys.path.insert(0, 'fictive-project')
from northstar import Project, build_report
r = build_report([Project('1', 'Alpha', 'active', ['Roadmap'])])
assert r['total'] == 1 and r['tag_counts'] == {'roadmap': 1}
