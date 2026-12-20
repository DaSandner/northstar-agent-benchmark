from pathlib import Path
html = Path('fictive-project/dashboard/index.html').read_text()
css = Path('fictive-project/dashboard/styles.css').read_text()
assert 'viewport' in html and 'aria-live' in html
assert '@media' in css and 'max-width' in css
assert 'id="search"' in html and 'id="status"' in html
