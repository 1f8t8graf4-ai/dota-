"""Join the static site into one portable UTF-8 HTML file."""
from pathlib import Path
import base64, mimetypes, re,sys
root=Path('dist')
html=(root/'index.html').read_text()
def embed(m):
    body=(root/m[1]).read_text().replace('</script','<\\/script')
    return '<script>\n'+body+'\n</script>'
def uri(path):
    return 'data:'+mimetypes.guess_type(path)[0]+';base64,'+base64.b64encode((root/path).read_bytes()).decode()
css=(root/'style.css').read_text()
css=re.sub(r'url\((assets/[^)]+)\)',lambda m:'url('+uri(m[1])+')',css)
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>')
html=re.sub(r'<link rel="preload"[^>]+>','',html)
html=re.sub(r'"(assets/(?:mark.svg|su25.webp))"',lambda m:'"'+uri(m[1])+'"',html)
html=re.sub(r'<script src="([^"]+)"></script>',embed,html)
Path(sys.argv[1]).write_text(html)
