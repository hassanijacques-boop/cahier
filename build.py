# -*- coding: utf-8 -*-
"""Construit le site Le Cahier."""
import json, sys
sys.path.insert(0, '/workspace/cahier')
import fiches_ce, fiches_cm

F = fiches_ce.F1 + fiches_cm.F2
ids = [x["id"] for x in F]
assert len(ids) == len(set(ids)), "ids en double"
for x in F:
    assert x["memo"] and x["exos"] and x["corrige"], x["id"]

tpl = open('/workspace/cahier/template.html', encoding='utf-8').read()
html = tpl.replace("__FICHES__", json.dumps(F, ensure_ascii=False, separators=(",", ":")))
open('/workspace/cahier/index.html', 'w', encoding='utf-8').write(html)

import collections
print("fiches:", len(F))
print("par niveau:", dict(sorted(collections.Counter(x["niveau"] for x in F).items())))
print("par matière:", dict(collections.Counter(x["matiere"] for x in F)))
print("exercices total:", sum(len(x["exos"]) for x in F))
print("taille:", len(html))
