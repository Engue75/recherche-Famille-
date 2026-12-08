#!/usr/bin/env python3
"""Arbre de la famille en planches détaillées (notes de chaque personne) : arbre/planches.html puis PDF (A3 paysage, une planche par page).
L'arbre principal (gravure) est fait par arbre/gravure.py à partir des mêmes PLANCHES.

Usage : python3 arbre/construire.py [--pdf]   ·   anglais : LANGUE=en python3 arbre/construire.py --pdf (→ en/planches-en.html, textes dans arbre/textes-en.json)
Données : PLANCHES ci-dessous, positionnées à la main (col, rang) pour la lisibilité.
Code visuel : case rouge = personne trouvée par la recherche ; point rouge = fait nouveau sur une personne déjà connue ;
liseré et trait d'or = lignée directe selon la famille ; trait plein = lien prouvé par une archive,
tirets = lien selon la famille ou à vérifier, pointillés + « ? » = hypothèse.
"""
import html, os, shutil, subprocess, sys, textwrap

ICI = os.path.dirname(os.path.abspath(__file__))
W, H = 216, 140          # carte
PX, PY = 236, 178        # pas des colonnes et des rangs
GAUCHE, HAUT = 150, 30   # marge des étiquettes d'époque

# Personne : (id, col, rang, nom, dates, conjoint, notes, genre)
# genre : "t" trouvaille (case rouge), "" connu ; notes : liste de faits nouveaux (point rouge) ou "~texte" (note neutre)
# Lien : (parent, enfant, preuve)  preuve : "a" archive, "f" famille / à vérifier, "h" hypothèse, "g" générations inconnues
PLANCHES = [
 {
  "id": "p1", "num": "I", "titre": "Les origines, 1200 – 1597",
  "chapo": "Avant la recherche, l'arbre de la famille commençait à Oliver, mort en 1597. Les actes des comtes d'Ormond et les chartes des abbayes font maintenant remonter la lignée jusqu'au chevalier qui a fondé Tullaghanbrogue.",
  "rangs": ["avant 1208", "v. 1230 – 1247", "1260 – 1328", "1413 – 1428", "1494", "v. 1500", "v. 1537 – 1543", "1543 – 1550", "1574", "† 1597"],
  "personnes": [
   ("william1", 2, 0, "William", "chevalier, avant 1208", "", ["donne l'église de Tullaghanbrogue à l'abbaye St Thomas de Dublin (charte lue)"], "", ),
   ("william2", 2, 1, "William, son fils", "v. 1230 – 1247", "∞ Isabel", ["« ma terre de Thulachanbroc » (charte de Duiske)", "1247 : un fief pour Tullaghanbrogue"], "t"),
   ("geoffrey", 0.6, 2, "Geoffrey", "évêque d'Ossory, 1260 – 1287", "", ["nommé parmi les ancêtres dans l'acte de 1317"], ""),
   ("william3", 2, 2, "William", "chevalier, sénéchal de Kilkenny, 1312", "", ["1317 : donne Rosconnell à son fils James (Ormond Deeds)"], "t"),
   ("richard", 2, 3, "Richard", "v. 1413", "", ["paie les 20 shillings dus pour Tullaghanbrogue (Ormond Deeds)"], "t"),
   ("sept", 3.3, 3, "Sept St Leger en 1428", "un seul acte, 8 mars 1428", "", ["Willig, Henry de Kilkenny et son fils William, Edmund et James fils de John, Patrick, John"], "t"),
   ("patrick1", 2, 4, "Patrick", "« chef de sa nation », 1494", "", ["souche commune des deux branches ? (hypothèse)"], "t"),
   ("edmund1", 2, 5, "Edmund", "v. 1500 – 1525", "", ["loue Rosconnell aux Mac Gillepatrick contre un mouton et du beurre"], "t"),
   ("katherine", 3.05, 5, "Katherine", "née v. 1454", "", ["veuve de 90 ans, témoin en 1544, « fille dudit Patrick »"], "t"),
   ("william4", 4.1, 5, "William", "de Ballyfennon", "", ["père de James (acte de 1543)"], "t"),
   ("oliver1", 2, 6, "Oliver", "1537", "", ["« Lord of Tullaghanbrogh and Baron of Rosconyll »"], "t"),
   ("james_b", 4.1, 6, "James de Ballyfennon", "1543", "∞ Ægidia Tobin", ["prouve la possession de son grand-père Patrick"], ""),
   ("patrick2", 2, 7, "Patrick", "seigneur, 1543 – 1569", "∞ Johanna Grace", ["1550 : récite lui-même ses quatre générations devant la Chancellerie"], ""),
   ("patrick_g", 4.1, 7, "Patrick, le greffier", "† 1608, branche de la ville", "∞ Margaret Shee", ["homme d'affaires du comte d'Ormond, 1585 – 1603"], ""),
   ("edmund2", 2, 8, "Edmund fitz Patrick", "pardonné en 1574", "", [], ""),
   ("oliver2", 2, 9, "Oliver", "† 1597, seigneur", "∞ Ellen Comerford", ["~tombe à Grove · suite planche II"], ""),
  ],
  "liens": [
   ("william1", "william2", "a"), ("william2", "william3", "g"), ("geoffrey", "william3", "h"), ("william3", "richard", "g"),
   ("richard", "patrick1", "g"), ("patrick1", "edmund1", "a"), ("patrick1", "katherine", "a"), ("patrick1", "william4", "h"),
   ("edmund1", "oliver1", "a"), ("william4", "james_b", "a"), ("oliver1", "patrick2", "a"), ("james_b", "patrick_g", "a"),
   ("patrick2", "edmund2", "f"), ("edmund2", "oliver2", "h"),
  ],
  "direct": ["william1", "william2", "william3", "richard", "patrick1", "edmund1", "oliver1", "patrick2", "edmund2", "oliver2"],
  "etiquettes": {("william2", "william3"): "un siècle sans filiation", ("william3", "richard"): "filiation inconnue",
                 ("richard", "patrick1"): "filiation inconnue", ("patrick1", "william4"): "le même Patrick ?",
                 ("edmund2", "oliver2"): "fils ou frère ?", ("geoffrey", "william3"): "parent"},
 },
 {
  "id": "p2", "num": "II", "titre": "Tullaghanbrogue, 1597 – 1696",
  "chapo": "La branche aînée, du dernier seigneur enterré à Grove jusqu'aux proscriptions de 1691 et 1696. C'est la partie que l'arbre de la famille connaissait déjà ; la recherche y ajoute des frères, un second George, et corrige des dates.",
  "rangs": ["† 1597", "v. 1600 – 1625", "v. 1625 – 1671", "v. 1650 – 1696", "v. 1690 – 1704"],
  "personnes": [
   ("oliver2", 3, 0, "Oliver", "† 1597, seigneur", "∞ Ellen Comerford", ["~suite de la planche I"], ""),
   ("george_m", 1.9, 1, "George, marchand", "de Kilkenny, 1593 – 1609", "", ["vend une terre avec Edmund en 1609 : un autre George que le seigneur"], "t"),
   ("edmund3", 3, 1, "Edmund", "† 1625", "∞ Élisabeth (Sweetman ?)", ["tient le domaine de 1607 (inquisition de Thomastown)"], ""),
   ("thomas", 4.3, 1, "Thomas fitz Oliver", "pardonné en 1602", "", [], "t"),
   ("robert", 5.3, 1, "Robert fitz Oliver", "pardonné en 1602", "", [], "t"),
   ("anthony_v", 0.9, 2, "Anthony, de la ville", "† 1667", "∞ Lucia Langton", [], ""),
   ("george", 3, 2, "George", "v. 1603, dépossédé en 1653", "∞ Megge Rothe", [], ""),
   ("oliver3", 4.3, 2, "Oliver", "mort jeune", "", [], ""),
   ("patrick_v", 5.3, 2, "Patrick, de la ville", "† 1671", "∞ Mary Wading", [], ""),
   ("geoffrey_n", 7.0, 2, "Geoffrey de Newtown", "rétabli en 1661, proscrit en 1691", "", ["~branche cadette ; père d'Anthony selon le pedigree de 1777"], ""),
   ("bartholomew", 0.3, 3, "Bartholomew", "fils d'Anthony", "", [], ""),
   ("edmond", 1.3, 3, "Edmond", "fils d'Anthony", "", [], ""),
   ("anthony", 2.75, 3, "Anthony fitz George", "proscrit en 1691 et 1696", "∞ Cecilia Archer", ["mars 1696 : le jury le tient pour réfugié outre-mer (hypothèse forte)"], ""),
   ("patrick_d", 4.8, 3, "Patrick « of Derrin »", "proscrit le 20 avril 1691", "∞ une Archer", ["aucune enquête du 25 avril 1694 dans les sources"], ""),
   ("james_fj", 6.5, 3.95, "James fitz Jeffery", "proscrit en 1691", "", [], ""),
   ("michael", 7.5, 3.95, "Michael", "de Fennerstown", "", ["~admis aux articles de Limerick le 17 mai 1692"], ""),
   ("john", 2.25, 4, "John", "† v. 1695", "∞ Honora Leigh", ["~suite planche III"], ""),
   ("patrick_m", 3.25, 4, "Patrick, marchand", "Kilkenny, vivant en 1723", "∞ Hellen Meagh", ["1704 : caution de cinq prêtres, 250 livres (registre imprimé, relu)"], ""),
   ("geoffrey_d", 4.35, 4, "Geoffrey « of Dizart »", "proscrit en 1691", "", [], ""),
   ("laurent", 5.35, 4, "Laurent", "1659 – 1737, en France", "", [], ""),
  ],
  "liens": [
   ("oliver2", "edmund3", "f"), ("oliver2", "thomas", "a"), ("oliver2", "robert", "a"),
   ("edmund3", "anthony_v", "f"), ("edmund3", "george", "a"), ("edmund3", "oliver3", "f"), ("edmund3", "patrick_v", "f"),
   ("anthony_v", "bartholomew", "f"), ("anthony_v", "edmond", "f"),
   ("george", "anthony", "f"), ("george", "patrick_d", "f"), ("george_m", "anthony", "h"),
   ("anthony", "john", "f"), ("anthony", "patrick_m", "h"), ("patrick_d", "geoffrey_d", "f"), ("patrick_d", "laurent", "f"),
   ("geoffrey_n", "james_fj", "a"), ("geoffrey_n", "michael", "f"),
  ],
  "direct": ["oliver2", "edmund3", "george", "anthony", "john"],
  "courbes": [("george_m", "anthony")],
  "etiquettes": {("george_m", "anthony"): "quel George ?", ("anthony", "patrick_m"): "frère de John ?"},
 },
 {
  "id": "p3", "num": "III", "titre": "La France, 1696 – aujourd'hui",
  "chapo": "Antoine et Mathieu passent en France vers 1696. Les registres paroissiaux d'Arras, de Condé, de Lille et de Saint-Omer font apparaître quatre enfants de Mathieu et une petite-fille que la famille ne connaissait pas. Entre 1800 et le XXe siècle, l'arbre reste à remplir.",
  "rangs": ["† v. 1695", "1683 – 1747", "1724 – 1794", "1772 – 1861", "1800", "XIXe – XXe s.", "", "aujourd'hui"],
  "personnes": [
   ("john", 2.6, 0, "John", "† v. 1695, Kilkenny", "∞ Honora Leigh", ["~suite de la planche II"], ""),
   ("patrick_m", 5.6, 0, "Patrick, marchand", "Kilkenny", "∞ Hellen Meagh", ["~planche II"], ""),
   ("antoine", 1.6, 1, "Antoine", "1683 – 1747", "", ["inhumé à Saint-Omer le 16 mai 1747 (registre)"], ""),
   ("mathieu", 3.1, 1, "Mathieu", "1695 – 1746, Culloden", "∞ Marie-Louise Dubois", ["Marie-Louise : † Saint-Omer 1774, à 82 ans (registre)"], ""),
   ("richard_f", 5.6, 1, "Richard", "1710 – 1745, Fontenoy", "", ["~ne peut pas être fils de Mathieu"], ""),
   ("jean_bertin", 1.8, 2, "Jean-Bertin", "1724 – 1794", "∞ Françoise Courtin", ["1746 : prisonnier en Angleterre (Kew)", "mariage à Saint-Omer, 1771 (registre)"], ""),
   ("richard_m", 2.8, 2, "Richard Magloire", "baptisé à Arras, 1726", "", ["le Richard « naufragé » de la famille ?"], "t"),
   ("brigitte", 3.8, 2, "Brigitte Christine", "Condé 1732 – Saint-Omer 1769", "", [], "t"),
   ("marie", 4.8, 2, "Marie", "inhumée à Lille, 1736", "", [], "t"),
   ("guillaume", 5.8, 2, "Guillaume « Billy »", "1737 – 1791", "", ["baptisé à Lille le 5 juin 1737 (registre)"], ""),
   ("louis_justin", 0.8, 3, "Louis-Justin", "1772 – 1851", "", ["1793 : élève du génie à Mézières"], ""),
   ("maurice", 1.8, 3, "Jean-Jacques-Maurice", "1774 – 1861", "∞ Louise Robertson", ["nom exact : Louise Isabelle Françoise Robertson"], ""),
   ("fanny", 2.85, 4, "Justine Thérèse Fanny", "née à Saint-Omer, 1800", "", [], "t"),
   ("jean_maurice", 3.3, 5, "Jean Maurice", "Paris, v. 1905", "", ["~écrit à Carrigan ; place à établir"], ""),
   ("baron", 4.3, 5, "« Baron of Tallaghan »", "Paris, 1969", "", ["~fait restaurer la tombe de Grove ; place à établir"], ""),
   ("jc", 1.8, 6, "Jean-Christophe", "le père", "", [], ""),
   ("engue", 1.8, 7, "Enguerrand", "aujourd'hui", "", [], ""),
   ("robert_n", 5.75, 3.3, "Robert de Fennerstown", "† 1730", "∞ Elinor Ryan (1729)", ["contrat de mariage, Registry of Deeds"], "t"),
   ("john_l", 6.75, 3.3, "John, « the last »", "† 1738, ville de Kilkenny", "", ["« le dernier de la famille de Ballyfinnan »"], "t"),
   ("patrick_b", 6.25, 4.4, "Patrick de Burnchurch", "v. 1705 – 1770", "∞ Mary Nowlan", ["stèle de Burnchurch ; rattachement inconnu"], "t"),
  ],
  "liens": [
   ("john", "antoine", "f"), ("john", "mathieu", "f"), ("patrick_m", "richard_f", "f"),
   ("mathieu", "jean_bertin", "a"), ("mathieu", "richard_m", "a"), ("mathieu", "brigitte", "a"), ("mathieu", "marie", "a"), ("mathieu", "guillaume", "a"),
   ("jean_bertin", "louis_justin", "a"), ("jean_bertin", "maurice", "a"), ("maurice", "fanny", "a"),
   ("maurice", "jc", "g"), ("jc", "engue", "a"),
  ],
  "direct": ["john", "mathieu", "jean_bertin", "maurice", "jc", "engue"],
  "etiquettes": {("maurice", "jc"): "générations à retrouver"},
  "zone": {"x0": 5.3, "x1": 7.35, "y0": 3.1, "y1": 5.15, "titre": "Restés en Irlande"},
 },
]

E = lambda s: html.escape(str(s), quote=True)


def lignes(texte, n):
    return textwrap.wrap(texte, n, break_long_words=False) or [""]


def carte(p, direct, x, y):
    pid, _, _, nom, dates, conj, notes, genre = p
    rouge = genre == "t"
    cls = "c" + (" t" if rouge else "") + (" d" if pid in direct else "")
    o = [f'<g class="{cls}"><rect x="{x}" y="{y}" width="{W}" height="{H}" rx="9"/>']
    if pid in direct:
        o.append(f'<rect class="bar" x="{x}" y="{y}" width="7" height="{H}" rx="3"/>')
    tx = x + 16
    taille = 18 if len(nom) <= 17 else 16 if len(nom) <= 21 else 14.5
    yy = y + 27
    o.append(f'<text class="nm" x="{tx}" y="{yy}" style="font-size:{taille}px">{E(nom)}</text>')
    yy += 20
    for l in lignes(dates, 31)[:2]:
        o.append(f'<text class="dt" x="{tx}" y="{yy}">{E(l)}</text>'); yy += 17
    if conj:
        o.append(f'<text class="sp" x="{tx}" y="{yy}">{E(conj)}</text>'); yy += 18
    yy += 2
    reste = (y + H - 8 - yy) // 15 + 1
    for n in notes:
        neutre = n.startswith("~")
        n = n.lstrip("~")
        ls = lignes(n, 31 if neutre or rouge else 29)
        for i, l in enumerate(ls):
            if reste <= 0: break
            if i == 0 and not neutre and not rouge:
                o.append(f'<circle class="pt" cx="{tx + 3}" cy="{yy - 4}" r="3.6"/>')
            dx = 11 if (not neutre and not rouge) else 0
            o.append(f'<text class="{"nn" if neutre else "nr"}" x="{tx + dx}" y="{yy}">{E(l)}</text>')
            yy += 15; reste -= 1
    o.append("</g>")
    return "".join(o)


def planche(pl):
    pos = {p[0]: (GAUCHE + p[1] * PX, HAUT + p[2] * PY) for p in pl["personnes"]}
    direct = set(pl["direct"])
    larg = max(x for x, _ in pos.values()) + W + 30
    haut = HAUT + len(pl["rangs"]) * PY - (PY - H) + 30
    haut = max(haut, max(y for _, y in pos.values()) + H + 30)
    o = [f'<svg class="pl" viewBox="0 0 {larg:.0f} {haut:.0f}" role="img" aria-label="{E(pl["titre"])}">']
    for i, r in enumerate(pl["rangs"]):
        y = HAUT + i * PY
        if i:
            o.append(f'<line class="rg" x1="0" x2="{larg:.0f}" y1="{y - (PY - H) / 2:.0f}" y2="{y - (PY - H) / 2:.0f}"/>')
        if r:
            o.append(f'<text class="ep" x="12" y="{y + H / 2 + 5:.0f}">{E(r)}</text>')
    if "zone" in pl:
        z = pl["zone"]
        x0, x1 = GAUCHE + z["x0"] * PX, GAUCHE + z["x1"] * PX
        y0, y1 = HAUT + z["y0"] * PY - 34, HAUT + z["y1"] * PY
        o.append(f'<rect class="zone" x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" rx="14"/>')
        o.append(f'<text class="zt" x="{x0 + 16:.0f}" y="{y0 + 24:.0f}">{E(z["titre"])}</text>')
    # liens : ordinaires d'abord, lignée directe par-dessus
    labs = []
    tri = sorted(pl["liens"], key=lambda l: (l[0] in direct and l[1] in direct))
    for a, b, preuve in tri:
        (xa, ya), (xb, yb) = pos[a], pos[b]
        x1, y1, x2, y2 = xa + W / 2, ya + H, xb + W / 2, yb
        d_ = a in direct and b in direct
        cls = "lk " + preuve + (" d" if d_ else "")
        if abs(yb - ya) < 1:  # même rang : trait horizontal entre les deux cartes
            xa2, xb2 = (xa + W, xb) if xa < xb else (xa, xb + W)
            yy = ya + H / 2
            o.append(f'<path class="{cls}" d="M{xa2},{yy} H{xb2}"/>')
            mx, my = (xa2 + xb2) / 2 - 30, yy - 12
        elif preuve == "g" or abs(x1 - x2) > 3.5 * PX or (a, b) in pl.get("courbes", ()):
            if (a, b) in pl.get("courbes", ()): x2 = xb + 26
            o.append(f'<path class="{cls}" d="M{x1},{y1} C{x1},{y1 + 70} {x2},{y2 - 70} {x2},{y2}"/>')
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        else:
            mid = y1 + (PY - H) / 2
            o.append(f'<path class="{cls}" d="M{x1},{y1} V{mid} H{x2} V{y2}"/>')
            mx, my = x2, (mid + y2) / 2
        lab = pl.get("etiquettes", {}).get((a, b))
        if lab:
            labs.append(f'<text class="lab" x="{mx + 8:.0f}" y="{my + 4:.0f}">{E(lab)}</text>')
        elif preuve == "h":
            labs.append(f'<text class="lab q" x="{mx + 6:.0f}" y="{my + 5:.0f}">?</text>')
    for p in pl["personnes"]:
        o.append(carte(p, direct, *pos[p[0]]))
    o += labs
    o.append("</svg>")
    return "".join(o)


def compte():
    vus, rouges, points = {}, set(), 0
    for pl in PLANCHES:
        for p in pl["personnes"]:
            if p[0] in vus: continue
            vus[p[0]] = p
            if p[7] == "t": rouges.add(p[0])
            elif any(not n.startswith("~") for n in p[6]): points += 1
    return len(vus), len(rouges), points


CSS = """
:root{color-scheme:light;--bg:#fff;--ink:#17203a;--mute:#5b6478;--rule:#e3e6ee;--line:#8a93a8;--azure:#1d3d8c;--gold:#b8901a;--goldsoft:#fbf3dc;
--red:#b3261e;--redsoft:#fdecea;--tint:#f5f6fa}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Source Sans 3",system-ui,sans-serif}
.chief{height:12px;background:#d9ae2b}
header{background:#1d3d8c;color:#fff;padding:34px 5vw 30px;background-image:repeating-linear-gradient(45deg,transparent 0 46px,rgba(255,255,255,.12) 46px 50px),repeating-linear-gradient(-45deg,transparent 0 46px,rgba(255,255,255,.12) 46px 50px)}
h1{font:400 clamp(32px,4.6vw,52px)/1.05 "IM Fell English SC",Georgia,serif;margin:0 0 10px}
header p{margin:0;max-width:64ch;font-size:18px;color:#e9eefb}
.figs{display:flex;flex-wrap:wrap;gap:12px 36px;margin-top:20px}
.figs b{display:block;font:400 34px/1 "IM Fell English SC",Georgia,serif;color:#f4d77a}
.figs b.r{color:#ffb4ab}
.figs span{font-size:14px;color:#dfe6f7}
main{padding:0 5vw 40px}
.legende{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px 28px;margin:26px 0 8px;padding:18px 20px;border:1px solid var(--rule);border-radius:12px;background:var(--tint)}
.legende h2{grid-column:1/-1;font:400 22px "IM Fell English SC",Georgia,serif;margin:0}
.li{display:flex;gap:12px;align-items:center;font-size:15px}
.li svg{flex:none}
section.planche{margin-top:34px;break-before:page}
.ph{display:flex;gap:16px;align-items:baseline;flex-wrap:wrap}
.num{font:400 20px "IM Fell English SC",Georgia,serif;color:var(--gold)}
h2.t{font:400 clamp(26px,3vw,34px)/1.1 "IM Fell English SC",Georgia,serif;margin:0}
.chapo{color:var(--mute);max-width:80ch;margin:6px 0 14px}
.boite{overflow-x:auto;border:1px solid var(--rule);border-radius:12px;background:#fff}
svg.pl{display:block;width:100%;min-width:980px;height:auto}
.c rect{fill:#fff;stroke:var(--line);stroke-width:1.2}
.c.d rect{stroke:var(--gold);stroke-width:2;fill:var(--goldsoft)}
.c.t rect{fill:var(--redsoft);stroke:var(--red);stroke-width:2.2}
.c rect.bar{fill:var(--gold);stroke:none}
.nm{font-family:"IM Fell English SC",Georgia,serif;fill:var(--ink)}
.dt{font-size:14px;fill:var(--mute)}
.sp{font-size:14px;font-style:italic;fill:var(--ink)}
.nr{font-size:13px;fill:var(--red)}
.c.t .nr{fill:#7a1a14}
.nn{font-size:13px;font-style:italic;fill:var(--mute)}
.pt{fill:var(--red)}
.ep{font:400 15px "IM Fell English SC",Georgia,serif;fill:var(--mute)}
.rg{stroke:var(--rule)}
.lk{fill:none;stroke:var(--line);stroke-width:1.8;stroke-linecap:round}
.lk.f{stroke-dasharray:8 6}
.lk.h{stroke-dasharray:1.5 6;stroke-width:2.2}
.lk.g{stroke-dasharray:1.5 7;stroke-width:2.4}
.lk.d{stroke:var(--gold);stroke-width:4}
.lab{font-size:13px;font-style:italic;fill:var(--mute);paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}
.lab.q{font:700 18px "Source Sans 3",sans-serif;font-style:normal;fill:var(--mute)}
.zone{fill:#eef1f7;stroke:#cfd5e3;stroke-dasharray:6 5}
.zt{font:400 17px "IM Fell English SC",Georgia,serif;fill:var(--azure)}
.trouv{margin-top:30px}
.trouv ol{columns:2 360px;column-gap:40px;padding-left:22px;margin:10px 0 0}
.trouv li{break-inside:avoid;margin:0 0 10px}
.trouv b{color:var(--red);font-weight:600}
footer{padding:14px 0 0;color:var(--mute);font-size:14px;max-width:110ch}
footer a{color:var(--azure)}
@media print{
 @page{size:A3 landscape;margin:10mm}
 header{padding:18px 22px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 main{padding:0 6px}
 .boite{overflow:visible;border:0}
 svg.pl{min-width:0;max-height:225mm;width:auto;max-width:100%;margin:0 auto}
 section.planche{margin-top:0;break-before:page}
 @page haut{size:A3 portrait;margin:10mm}
 #p1{page:haut}
 #p1 svg.pl{max-height:345mm}
 .legende{margin-top:16px}
 .trouv{margin-top:22px}
}
"""

LEGENDE = """
<div class="legende" role="list"><h2>Comment lire l'arbre</h2>
<div class="li" role="listitem"><svg width="54" height="34"><rect x="2" y="2" width="50" height="30" rx="6" fill="#fdecea" stroke="#b3261e" stroke-width="2.2"/></svg><span><b>Case rouge</b> : une personne trouvée par la recherche, absente des arbres de la famille</span></div>
<div class="li" role="listitem"><svg width="54" height="34"><rect x="2" y="2" width="50" height="30" rx="6" fill="#fff" stroke="#8a93a8"/><circle cx="14" cy="17" r="4" fill="#b3261e"/><line x1="22" x2="44" y1="17" y2="17" stroke="#b3261e" stroke-width="2"/></svg><span><b>Point rouge</b> : un fait nouveau trouvé sur une personne déjà connue</span></div>
<div class="li" role="listitem"><svg width="54" height="34"><rect x="2" y="2" width="50" height="30" rx="6" fill="#fbf3dc" stroke="#b8901a" stroke-width="2"/><rect x="2" y="2" width="6" height="30" rx="3" fill="#b8901a"/></svg><span><b>Or</b> : la lignée directe, d’après les actes avant 1597 et la famille ensuite</span></div>
<div class="li" role="listitem"><svg width="54" height="34"><line x1="2" x2="52" y1="17" y2="17" stroke="#8a93a8" stroke-width="2"/></svg><span><b>Trait plein</b> : le lien est écrit dans une archive</span></div>
<div class="li" role="listitem"><svg width="54" height="34"><line x1="2" x2="52" y1="17" y2="17" stroke="#8a93a8" stroke-width="2" stroke-dasharray="8 6"/></svg><span><b>Tirets</b> : le lien vient de la famille, ou reste à vérifier</span></div>
<div class="li" role="listitem"><svg width="54" height="34"><line x1="2" x2="52" y1="17" y2="17" stroke="#8a93a8" stroke-width="2.4" stroke-dasharray="1.5 6" stroke-linecap="round"/></svg><span><b>Pointillés</b> : hypothèse, ou générations encore inconnues</span></div>
</div>
"""

TROUVAILLES = [
 ("La lignée remonte de 1597 à 1494, sans trou", " : en 1550, Patrick St Leger récite devant la Chancellerie son arrière-grand-père Patrick, puis Edmund, puis Oliver, puis lui (Calendar of Ormond Deeds)."),
 ("Les deux branches ont sans doute le même ancêtre", " : le Patrick « chef de sa nation » de 1494, père d'Edmund (Tullaghanbrogue) et de William (Ballyfennon). C'est une hypothèse."),
 ("Une tante de 90 ans", " : Katherine, « fille dudit Patrick », témoigne en 1544. Née vers 1454, c'est la plus ancienne femme de la famille connue par son prénom."),
 ("Le Moyen Âge se remplit", " : William, sénéchal de Kilkenny en 1312 ; Richard, qui paie pour Tullaghanbrogue vers 1413 ; sept St Leger nommés dans un seul acte en 1428."),
 ("L'évêque Geoffrey est bien de la famille", " : l'acte de 1317 le nomme parmi les ancêtres de William."),
 ("Deux George à Kilkenny", " : un George, marchand de la ville, vit en même temps qu'Edmund. Anthony « fitz George » pourrait être son fils plutôt que celui du seigneur (hypothèse)."),
 ("Les dates de 1691 corrigées", " : les St Leger sont proscrits les 20 et 21 avril 1691 ; aucune enquête du 25 avril 1694 n'apparaît dans les sources."),
 ("Les cinq prêtres de Patrick confirmés", " : en 1704, Patrick, marchand de Kilkenny, se porte caution de cinq prêtres, 250 livres en tout."),
 ("Quatre enfants de Mathieu", " : Richard Magloire (Arras, 1726), Brigitte Christine (Condé, 1732), Marie (Lille, 1736) et le baptême de Guillaume (Lille, 1737), d'après les registres. Les villes suivent les garnisons."),
 ("Une petite-fille inconnue", " : Justine Thérèse Fanny, fille de Jean-Jacques-Maurice et de Louise Isabelle Françoise Robertson, née à Saint-Omer en 1800."),
]


def page():
    n, r, pts = compte()
    corps = "".join(
        f'<section class="planche" id="{pl["id"]}"><div class="ph"><span class="num">Planche {pl["num"]}</span><h2 class="t">{E(pl["titre"])}</h2></div>'
        f'<p class="chapo">{E(pl["chapo"])}</p><div class="boite">{planche(pl)}</div></section>' for pl in PLANCHES)
    tr = "".join(f"<li><b>{E(a)}</b>{E(b)}</li>" for a, b in TROUVAILLES)
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arbre des Saint Leger, état de la recherche</title>
<meta name="claude:search" content="Arbre généalogique illustré d'une famille irlandaise passée en France, du Moyen Âge à aujourd'hui, en trois planches. Les cases rouges marquent les personnes trouvées par la recherche, les points rouges les faits nouveaux, le liseré doré la lignée directe. Se lit comme un tableau de descendance imprimé, à faire défiler ou à imprimer en A3.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="chief"></div>
<header><h1>L'arbre des Saint Leger</h1>
<p>De Tullaghanbrogue au Moyen Âge à Paris aujourd'hui. L'arbre de la famille, avec en rouge tout ce que la recherche a trouvé depuis septembre 2026. État au 7 décembre 2026.</p>
<div class="figs"><div><b>{n}</b><span>personnes</span></div><div><b class="r">{r}</b><span>trouvées par la recherche</span></div><div><b class="r">{pts}</b><span>faits nouveaux sur des personnes connues</span></div><div><b>1200</b><span>premier St Leger de Tullaghanbrogue</span></div></div></header>
<main>{LEGENDE}
<section class="trouv"><h2 class="t">Les dix trouvailles qui changent l'arbre</h2><ol>{tr}</ol></section>
<footer><p>Sources : actes des comtes d'Ormond (Curtis, <i>Calendar of Ormond Deeds</i>, 1932-1943), chartes de St Thomas et de Duiske, inquisitions et fiants, proscriptions de 1691 et 1696 (17e rapport du Deputy Keeper), liste des prêtres de 1704, registres paroissiaux du Nord et du Pas-de-Calais (index FamilySearch), papiers de la famille (livre des oncles, Pattou, pièces de 1777-1783). Le détail et les liens vers chaque source sont dans le dossier de recherche : <a href="https://github.com/Engue75/recherche-Famille-">github.com/Engue75/recherche-Famille-</a>. La lignée directe et la plupart des liens en tirets viennent de la tradition et des papiers de la famille : aucune archive publique ne les prouve encore.</p></footer>
{corps}
</main>
</body></html>"""


def anglais():
    """Version anglaise : textes des données traduits avant le dessin (la coupe des lignes en dépend),
    puis paires exactes FR→EN sur l'interface. S'arrête si un texte manque ou si une paire ne se trouve plus."""
    import json
    global PLANCHES, TROUVAILLES
    T = json.load(open(os.path.join(ICI, "textes-en.json"), encoding="utf-8"))
    D = T["donnees"]
    manque = set()
    def t(x):
        if not x: return x
        tilde = x.startswith("~")
        y = x.lstrip("~")
        if y not in D: manque.add(y); return x
        return ("~" if tilde else "") + D[y]
    for pl in PLANCHES:
        pl["titre"], pl["chapo"] = t(pl["titre"]), t(pl["chapo"])
        pl["rangs"] = [t(r) for r in pl["rangs"]]
        pl["personnes"] = [(p[0], p[1], p[2], t(p[3]), t(p[4]), t(p[5]), [t(n) for n in p[6]], p[7]) for p in pl["personnes"]]
        pl["etiquettes"] = {k: t(v) for k, v in pl.get("etiquettes", {}).items()}
        if "zone" in pl: pl["zone"]["titre"] = t(pl["zone"]["titre"])
    TROUVAILLES = [(t(a), t(b)) for a, b in TROUVAILLES]
    if manque:
        sys.exit("Textes sans traduction dans arbre/textes-en.json :\n" + "\n".join(sorted(manque)))
    h = page()
    for fr, en in T["interface"]:
        if fr not in h: sys.exit("Texte d'interface introuvable (modifié en français ?) : " + fr[:80])
        h = h.replace(fr, en)
    return h


if __name__ == "__main__":
    en = os.environ.get("LANGUE") == "en"
    racine = os.path.dirname(ICI)
    if en:
        sortie, pdf = os.path.join(racine, "en", "planches-en.html"), os.path.join(racine, "en", "St-Leger-Family-Tree-plates.pdf")
        contenu = anglais()
    else:
        sortie, pdf = os.path.join(ICI, "planches.html"), os.path.join(ICI, "Planches-St-Leger.pdf")
        contenu = page()
    open(sortie, "w", encoding="utf-8").write(contenu)
    print("écrit", sortie, compte())
    if "--pdf" in sys.argv:
        chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                        f"--print-to-pdf={pdf}", "file://" + sortie], check=True, capture_output=True)
        print("écrit", pdf)
