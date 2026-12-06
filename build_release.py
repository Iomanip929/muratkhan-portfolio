"""Generate the InfinityFree release from the maintained source files."""
from pathlib import Path
root = Path(__file__).resolve().parent
site = root / 'site'
html = (site / 'index.html').read_text(encoding='utf-8')
css = (site / 'assets/style.css').read_text(encoding='utf-8')
content = (site / 'assets/content.js').read_text(encoding='utf-8')
app = (site / 'assets/app.js').read_text(encoding='utf-8')
for tag in ['<link rel="stylesheet" href="assets/style.css">','<script defer src="assets/content.js"></script>','<script defer src="assets/app.js"></script>']:
    if html.count(tag) != 1:
        raise ValueError('Expected one source asset reference: ' + tag)
html = html.replace('<link rel="stylesheet" href="assets/style.css">', '<style>\n'+css+'\n</style>')
for name in ('content','app'):
    html = html.replace(f'<script defer src="assets/{name}.js"></script>', '')
for script in (content, app):
    if '</script' in script.lower():
        raise ValueError('Unexpected script closing tag in source')
html = html.replace('</body>', '<script>\n'+content+'\n</script><script>\n'+app+'\n</script></body>')
output = root / 'release' / 'index.html'
output.parent.mkdir(exist_ok=True)
output.write_text(html, encoding='utf-8')
print(f'Built {output.relative_to(root)} ({output.stat().st_size} bytes)')
