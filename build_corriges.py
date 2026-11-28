# -*- coding: utf-8 -*-
"""Génère corriges.html : tous les corrigés, à part, imprimables."""
import json, sys, html, collections
sys.path.insert(0, '/workspace/cahier')
import fiches_cp, fiches_ce, fiches_cm, fiches_sciences, fiches_plus1, fiches_plus2
import fiches_plus3, fiches_problemes, fiches_comprehension, fiches_problemes2
import fiches_comprehension2, fiches_cp2
import eval_p1, eval_p2, eval_p3, eval_p4, eval_p5, fiches_finales

F = (fiches_cp.F4 + fiches_cp2.FC + fiches_finales.FD + fiches_ce.F1 + fiches_cm.F2 + fiches_sciences.F3
     + fiches_plus1.F5 + fiches_plus2.F6 + fiches_plus3.F7 + fiches_problemes.F8
     + fiches_comprehension.F9 + fiches_problemes2.FA + fiches_comprehension2.FB
     + eval_p1.E1 + eval_p2.E2 + eval_p3.E3 + eval_p4.E4 + eval_p5.E5)

NIV = ["CP", "CE1", "CE2", "CM1", "CM2"]
out = []
out.append("""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Corrigés — Le Cahier</title>
<style>
body{font-family:Georgia,serif;max-width:800px;margin:0 auto;padding:22px 16px;color:#1B2440;background:#FFFDF6;line-height:1.5}
h1{font-family:system-ui,sans-serif;font-size:24px;border-bottom:3px solid #1B2440;padding-bottom:8px}
h2{font-family:system-ui,sans-serif;font-size:19px;margin-top:30px;background:#1B2440;color:#fff;padding:7px 11px;border-radius:6px}
h3{font-family:system-ui,sans-serif;font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:#5A6274;margin-top:20px;border-bottom:1px solid #E7E2D4}
.f{margin-bottom:13px;page-break-inside:avoid}
.tt{font-weight:bold;font-size:14px;margin-bottom:3px}
li{font-size:12.5px;margin-bottom:2px}
ul{margin:0;padding-left:19px}
.note{background:#fff;border-left:4px solid #E0533D;padding:9px 12px;font-size:12.5px;margin:14px 0}
a{color:#23618F}
@media print{body{background:#fff} h2{background:#000} .note{border-color:#000}}
</style></head><body>
<h1>Corrigés — Le Cahier</h1>
<div class="note">Ce fichier est fait pour le parent ou l'enseignant. Ne le laissez pas ouvert à côté de l'élève :
le but est qu'il cherche d'abord. <br><a href="./">← Revenir aux fiches</a></div>
""")

for niv in NIV:
    fiches = [x for x in F if x["niveau"] == niv]
    if not fiches:
        continue
    out.append(f"<h2>{niv} — {len(fiches)} fiches</h2>")
    for mat in ["Français", "Maths", "Problèmes", "Compréhension", "Sciences", "Histoire",
                "Géographie", "EMC", "Questionner le monde", "Découverte du monde", "Évaluation"]:
        sub = [x for x in fiches if x["matiere"] == mat]
        if not sub:
            continue
        out.append(f"<h3>{html.escape(mat)}</h3>")
        for x in sub:
            out.append('<div class="f"><div class="tt">' + html.escape(x["titre"]) + "</div><ul>")
            for c in x["corrige"]:
                out.append("<li>" + html.escape(c) + "</li>")
            out.append("</ul></div>")

out.append("<p style='margin-top:30px;font-size:11px;color:#5A6274'>École La Rose — Le Cahier · corrigés générés automatiquement.</p></body></html>")

html_txt = "\n".join(out)
open('/workspace/cahier/corriges.html', 'w', encoding='utf-8').write(html_txt)
print("corrigés:", len(F), "fiches |", len(html_txt), "octets")
