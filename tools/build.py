"""Build the single-file game from src/parts/* (in name order).
   Writes src/index.html (used by mkweb.py) and /home/claude/gecko-house/index.html (작업용·아이용).
   Usage: python3 tools/build.py [--check]"""
import pathlib, sys, hashlib
R = pathlib.Path(__file__).resolve().parent.parent
parts = sorted((R / 'src' / 'parts').glob('*'))
html = ''.join(p.read_text() for p in parts)
targets = [R / 'src' / 'index.html', pathlib.Path('/home/claude/gecko-house/index.html')]
if '--check' in sys.argv:
    for t in targets:
        same = t.exists() and t.read_text() == html
        print(('same  ' if same else 'DIFF  ') + str(t))
    sys.exit(0)
for t in targets:
    if t.parent.exists(): t.write_text(html)
print('built from', len(parts), 'parts:', ', '.join(p.name for p in parts), '| sha', hashlib.sha256(html.encode()).hexdigest()[:10])
