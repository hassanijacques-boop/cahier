# -*- coding: utf-8 -*-
import json, sys, collections
sys.path.insert(0, '/workspace/cahier')
import fiches_cp, fiches_ce, fiches_cm, fiches_sciences, fiches_plus1, fiches_plus2, fiches_plus3
import fiches_problemes, fiches_comprehension, fiches_problemes2, fiches_comprehension2, fiches_cp2
import eval_p1, eval_p2, eval_p3, eval_p4, eval_p5, fiches_finales

F = fiches_cp.F4 + fiches_ce.F1 + fiches_cm.F2 + fiches_sciences.F3 + fiches_plus1.F5 + fiches_plus2.F6 + fiches_plus3.F7 + fiches_problemes.F8 + fiches_comprehension.F9 + fiches_problemes2.FA + fiches_comprehension2.FB + fiches_cp2.FC + fiches_finales.FD + eval_p1.E1 + eval_p2.E2 + eval_p3.E3 + eval_p4.E4 + eval_p5.E5
# ids uniques
ordre = collections.Counter()
for x in F:
    k = x["niveau"].lower()
    ordre[k] += 1
    x["id"] = "%s-%s-%d" % (k, x["matiere"][:2].lower(), ordre[k])
ids = [x["id"] for x in F]
assert len(ids) == len(set(ids)), "ids doubles"
for x in F:
    assert x["memo"] and x["exos"] and x["corrige"], x["id"]

tpl = open('/workspace/cahier/template.html', encoding='utf-8').read()
html = tpl.replace("__FICHES__", json.dumps(F, ensure_ascii=False, separators=(",", ":")))
open('/workspace/cahier/index.html', 'w', encoding='utf-8').write(html)

print("fiches:", len(F))
print("par niveau:", dict(sorted(collections.Counter(x["niveau"] for x in F).items())))
print("par matière:", dict(collections.Counter(x["matiere"] for x in F)))
print("exercices:", sum(len(x["exos"]) for x in F))
print("taille:", len(html))
