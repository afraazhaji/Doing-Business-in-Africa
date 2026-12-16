"""Rebuild mindmap/index.html from src/template.html + src/mindmap-data.json (run from anywhere).
Edit the JSON (or build_data.py, which regenerates it), then run: python3 mindmap/src/build.py"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, 'mindmap-data.json')))
def j(x): return json.dumps(x, ensure_ascii=False, separators=(',', ':'))
out = '{\n"meta":' + j(d['meta']) + ',\n"nodes":[\n' + ',\n'.join(j(n) for n in d['nodes']) + '\n],\n"links":[\n' + ',\n'.join(j(l) for l in d['links']) + '\n]\n}'
out = out.replace('</', '<\\/')
t = open(os.path.join(here, 'template.html')).read()
assert '/*__DATA__*/null' in t
open(os.path.join(here, '..', 'index.html'), 'w').write(t.replace('/*__DATA__*/null', out))
