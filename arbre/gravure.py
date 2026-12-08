#!/usr/bin/env python3
"""L'arbre de la famille en gravure (choisi par Engue le 2026-12-08 parmi trois propositions) : arbre/arbre.html + PDF A1.

Usage : python3 arbre/gravure.py [--pdf]   ·   anglais : LANGUE=en python3 arbre/gravure.py --pdf (→ en/arbre-en.html)
Données : PLANCHES de arbre/construire.py (personnes, liens, lignée directe), traduites par textes-en.json en anglais ;
positions de l'arbre dans LA ci-dessous ; faits du 2026-12-08 (EXIL.md §3.14) ajoutés dans X.
Le détail planche par planche (notes de chaque personne) reste produit par construire.py → arbre/planches.html.
Dessin : tronc = lignée directe ; cartouches rouges = trouvailles ; point rouge = fait nouveau ; pointillés = lien supposé
(h, g) ; rameau coupé = personne sans parent connu. Feuillage tiré au hasard avec une graine fixe (R) : même dessin à chaque fois.
"""
import html, math, os, random, re, subprocess, sys, textwrap

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import construire as C  # noqa: E402

EN = os.environ.get("LANGUE") == "en"
ANCIENNE = C.anglais() if EN else C.page()   # traduit C.PLANCHES et C.TROUVAILLES en place si anglais

X = {
    "fr": {"john_l": "frère et héritier de Robert (acte de 1736)", "geoffrey_n": "décret d'« innocent papist », 1662-1663 (index de 1825)",
           "freres": "frères", "titre": "Généalogie de la maison de Saint Leger",
           "sous_titre": "de Tullaghanbrogue, au comté de Kilkenny, jusqu'à nos jours",
           "rouge": "En rouge", "rouge2": " : trouvé par la recherche depuis septembre 2026", "point": "fait nouveau sur une personne déjà connue",
           "suppose": "lien supposé", "coupe": "rameau coupé : rattachement inconnu",
           "tronc": "Le tronc suit la lignée directe : les actes jusqu’en 1597, la famille ensuite.",
           "etat": "État de la recherche au 8 décembre 2026", "compte": "{n} personnes, dont {r} trouvées par la recherche",
           "page": "Arbre des Saint Leger, état de la recherche", "lang": "fr",
           "desc": "Arbre généalogique gravé d'une famille irlandaise passée en France, du Moyen Âge à aujourd'hui : un seul tronc pour la lignée directe, cartouches dans le feuillage, trouvailles de la recherche en rouge. Affiche à faire défiler ou à imprimer en A1."},
    "en": {"john_l": "brother and heir of Robert (deed of 1736)", "geoffrey_n": "“innocent papist” decree, 1662-1663 (1825 index)",
           "freres": "brothers", "titre": "Genealogy of the House of Saint Leger",
           "sous_titre": "of Tullaghanbrogue, County Kilkenny, to the present day",
           "rouge": "In red", "rouge2": ": found by the research since September 2026", "point": "new fact about a person already known",
           "suppose": "supposed link", "coupe": "cut sprig: connection unknown",
           "tronc": "The trunk follows the direct line: the records up to 1597, the family after.",
           "etat": "State of the research at 8 December 2026", "compte": "{n} people, {r} of them found by the research",
           "page": "The Saint Leger family tree, state of the research", "lang": "en",
           "desc": "Engraved family tree of an Irish family that moved to France, from the Middle Ages to today: one trunk for the direct line, cartouches in the foliage, the research findings in red. A poster to scroll or to print in A1."},
}["en" if EN else "fr"]

E = lambda s: html.escape(str(s), quote=True)

P, LIENS, DIRECT, ETIQ = {}, [], set(), {}
for pl in C.PLANCHES:
    for pid, _, _, nom, dates, conj, notes, genre in pl["personnes"]:
        if pid in P:
            continue
        P[pid] = dict(id=pid, nom=nom, dates=dates, conj=conj,
                      notes=[n for n in notes if not n.startswith("~suite")], t=genre == "t")
    for l in pl["liens"]:
        if l not in LIENS:
            LIENS.append(l)
    DIRECT |= set(pl["direct"])
    ETIQ.update(pl.get("etiquettes", {}))

# EXIL.md §3.14 (2026-12-08) : Robert et John, frères (mémorial 58331) ; décret d'innocence de Geoffry (1662-1663)
P["john_l"]["notes"].insert(0, X["john_l"])
P["geoffrey_n"]["notes"].append(X["geoffrey_n"])
LIENS.append(("robert_n", "john_l", "frere"))
ETIQ[("robert_n", "john_l")] = X["freres"]

for p in P.values():
    p["fait"] = (not p["t"]) and any(not n.startswith("~") for n in p["notes"])

SEIGNEURS = {"oliver1", "patrick2", "oliver2", "edmund3", "george"}

# Disposition commune (col par rapport au tronc, rang = génération, 0 = v. 1200)
LA = {
    "william1": (0, 0), "william2": (0, 1), "geoffrey": (-1.3, 1.55), "william3": (0, 2),
    "richard": (0, 3), "sept": (1.4, 3), "patrick1": (0, 4),
    "edmund1": (0, 5), "katherine": (-1.25, 5), "william4": (1.55, 5),
    "oliver1": (0, 6), "james_b": (1.55, 6), "patrick2": (0, 7), "patrick_g": (1.55, 7),
    "edmund2": (0, 8), "oliver2": (0, 9),
    "edmund3": (0, 10), "george_m": (-2.45, 10), "thomas": (1.2, 10), "robert": (2.35, 10),
    "george": (0, 11), "anthony_v": (-1.2, 11), "oliver3": (1.2, 11), "patrick_v": (2.35, 11), "geoffrey_n": (-3.55, 11),
    "anthony": (0, 12), "edmond": (-1.2, 12), "bartholomew": (-2.35, 12), "patrick_d": (2.35, 12),
    "james_fj": (-3.5, 12), "michael": (-4.65, 12),
    "john": (0, 13), "patrick_m": (1.2, 13), "geoffrey_d": (2.35, 13), "laurent": (3.5, 13),
    "mathieu": (0, 14), "antoine": (-1.2, 14), "richard_f": (1.2, 14),
    "robert_n": (3.5, 14.1), "john_l": (4.65, 14.1), "patrick_b": (4.08, 15.2),
    "jean_bertin": (0, 15), "richard_m": (-1.2, 15), "brigitte": (-2.35, 15), "marie": (1.2, 15), "guillaume": (2.35, 15),
    "maurice": (0, 16), "louis_justin": (-1.2, 16),
    "fanny": (1.2, 17), "jean_maurice": (-1.35, 17.55), "baron": (2.45, 17.55),
    "jc": (0, 18), "engue": (0, 19),
}
assert set(LA) == set(P), set(P) ^ set(LA)



def wrap(t, n):
    return textwrap.wrap(t, n, break_long_words=False) or [""]


def tw(s, size, k=0.5):
    return len(s) * size * k


def fit(s, size, maxw, k=0.5):
    return min(size, maxw / max(1, len(s) * k))


def cubic(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1])


def bez(pts):
    (a, b, c, d) = pts
    return f"M{a[0]:.1f},{a[1]:.1f} C{b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {d[0]:.1f},{d[1]:.1f}"


def dans(x, y, rects, marge=0):
    return any(r[0] - marge <= x <= r[2] + marge and r[1] - marge <= y <= r[3] + marge for r in rects)


def ecu(x, y, w, style, ident="e"):
    """Écu de la famille : d'azur fretté d'argent, au chef d'or. style = 'grave' (hachures héraldiques), 'couleur', 'trait'."""
    h = w * 1.18
    d = (f"M{x - w/2:.1f},{y:.1f} H{x + w/2:.1f} V{y + h*0.55:.1f} "
         f"C{x + w/2:.1f},{y + h*0.82:.1f} {x + w*0.18:.1f},{y + h*0.93:.1f} {x:.1f},{y + h:.1f} "
         f"C{x - w*0.18:.1f},{y + h*0.93:.1f} {x - w/2:.1f},{y + h*0.82:.1f} {x - w/2:.1f},{y + h*0.55:.1f} Z")
    chef = h * 0.27
    ink = {"grave": "#2a241c", "couleur": "#3a2a18", "trait": "#2b2b2b"}[style]
    o = [f'<clipPath id="clip-{ident}"><path d="{d}"/></clipPath><g clip-path="url(#clip-{ident})">']
    if style == "couleur":
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{h}" fill="#2f4f8f"/>')
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="#d8ad3c"/>')
        band, bst = "#f1ece0", ink
    elif style == "grave":
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{h}" fill="url(#azur-{ident})"/>')
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="url(#or-{ident})"/>')
        band, bst = "#f2ead6", ink
    else:
        band, bst = "none", ink
    # fretté : trois bandes dans chaque sens, sous le chef
    bw = w * 0.11
    cy, L, pas = y + chef + (h - chef) * 0.42, h, w * 0.42
    fond = band if band != "none" else "#fbfaf7"
    for s in (1, -1):
        for k in (-2, -1, 0, 1, 2):
            cx = x + k * pas
            seg = f'x1="{cx - L:.1f}" y1="{cy + s*L:.1f}" x2="{cx + L:.1f}" y2="{cy - s*L:.1f}"'
            o.append(f'<line {seg} stroke="{bst}" stroke-width="{bw + max(1.6, w/40):.1f}"/><line {seg} stroke="{fond}" stroke-width="{bw:.1f}"/>')
    if style == "couleur":
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="#d8ad3c"/>')
    elif style == "grave":
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="#f2ead6"/><rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="url(#or-{ident})"/>')
    else:
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="#fbfaf7"/>')
    o.append(f'<line x1="{x - w/2}" x2="{x + w/2}" y1="{y + chef}" y2="{y + chef}" stroke="{ink}" stroke-width="{max(1, w/60):.1f}"/></g>')
    o.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{max(1.2, w/45):.1f}"/>')
    defs = ""
    if style == "grave":
        defs = (f'<pattern id="azur-{ident}" width="6" height="5" patternUnits="userSpaceOnUse"><rect width="6" height="5" fill="#f2ead6"/>'
                f'<line x1="0" x2="6" y1="2.5" y2="2.5" stroke="{ink}" stroke-width="1.3"/></pattern>'
                f'<pattern id="or-{ident}" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="0.95" fill="{ink}"/></pattern>')
    return f"<defs>{defs}</defs>" + "".join(o), h


def wrap(t, n):
    return textwrap.wrap(t, n, break_long_words=False) or [""]


def tw(s, size, k=0.5):
    return len(s) * size * k


def fit(s, size, maxw, k=0.5):
    return min(size, maxw / max(1, len(s) * k))


def cubic(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1])


def bez(pts):
    (a, b, c, d) = pts
    return f"M{a[0]:.1f},{a[1]:.1f} C{b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {d[0]:.1f},{d[1]:.1f}"


def dans(x, y, rects, marge=0):
    return any(r[0] - marge <= x <= r[2] + marge and r[1] - marge <= y <= r[3] + marge for r in rects)


def ecu(x, y, w, style, ident="e"):
    """Écu de la famille : d'azur fretté d'argent, au chef d'or. style = 'grave' (hachures héraldiques), 'couleur', 'trait'."""
    h = w * 1.18
    d = (f"M{x - w/2:.1f},{y:.1f} H{x + w/2:.1f} V{y + h*0.55:.1f} "
         f"C{x + w/2:.1f},{y + h*0.82:.1f} {x + w*0.18:.1f},{y + h*0.93:.1f} {x:.1f},{y + h:.1f} "
         f"C{x - w*0.18:.1f},{y + h*0.93:.1f} {x - w/2:.1f},{y + h*0.82:.1f} {x - w/2:.1f},{y + h*0.55:.1f} Z")
    chef = h * 0.27
    ink = {"grave": "#2a241c", "couleur": "#3a2a18", "trait": "#2b2b2b"}[style]
    o = [f'<clipPath id="clip-{ident}"><path d="{d}"/></clipPath><g clip-path="url(#clip-{ident})">']
    if style == "couleur":
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{h}" fill="#2f4f8f"/>')
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="#d8ad3c"/>')
        band, bst = "#f1ece0", ink
    elif style == "grave":
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{h}" fill="url(#azur-{ident})"/>')
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="url(#or-{ident})"/>')
        band, bst = "#f2ead6", ink
    else:
        band, bst = "none", ink
    # fretté : trois bandes dans chaque sens, sous le chef
    bw = w * 0.11
    cy, L, pas = y + chef + (h - chef) * 0.42, h, w * 0.42
    fond = band if band != "none" else "#fbfaf7"
    for s in (1, -1):
        for k in (-2, -1, 0, 1, 2):
            cx = x + k * pas
            seg = f'x1="{cx - L:.1f}" y1="{cy + s*L:.1f}" x2="{cx + L:.1f}" y2="{cy - s*L:.1f}"'
            o.append(f'<line {seg} stroke="{bst}" stroke-width="{bw + max(1.6, w/40):.1f}"/><line {seg} stroke="{fond}" stroke-width="{bw:.1f}"/>')
    if style == "couleur":
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="#d8ad3c"/>')
    elif style == "grave":
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="#f2ead6"/><rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="url(#or-{ident})"/>')
    else:
        o.append(f'<rect x="{x - w/2}" y="{y}" width="{w}" height="{chef}" fill="#fbfaf7"/>')
    o.append(f'<line x1="{x - w/2}" x2="{x + w/2}" y1="{y + chef}" y2="{y + chef}" stroke="{ink}" stroke-width="{max(1, w/60):.1f}"/></g>')
    o.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{max(1.2, w/45):.1f}"/>')
    defs = ""
    if style == "grave":
        defs = (f'<pattern id="azur-{ident}" width="6" height="5" patternUnits="userSpaceOnUse"><rect width="6" height="5" fill="#f2ead6"/>'
                f'<line x1="0" x2="6" y1="2.5" y2="2.5" stroke="{ink}" stroke-width="1.3"/></pattern>'
                f'<pattern id="or-{ident}" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="0.95" fill="{ink}"/></pattern>')
    return f"<defs>{defs}</defs>" + "".join(o), h


W, H = 2000, 2830
CX, UX, RY = 1000, 172, 110
ROW0, SOL = 2455, 2585
CW = 170
INK, PAPER, RED = "#2a241c", "#f2ead6", "#a3271c"
R = random.Random(7)


def ytop():
    return rowy(19)


def cx(y):
    return CX + 7 * math.sin((ROW0 - y) / 310)


def hw(y):
    t = max(0, min(1, (SOL - y) / (SOL - ytop())))
    return 62 * (1 - t) ** 1.1 + 10


def rowy(r):
    return ROW0 - 94 * r if r <= 9.5 else ROW0 - 94 * 9.5 - 128 * (r - 9.5)


def pos(pid):
    c, r = LA[pid]
    y = rowy(r)
    return (cx(y) if c == 0 else CX + c * UX), y


def carte(p):
    x, y = pos(p["id"])
    nom, dates = p["nom"], wrap(p["dates"], 25)
    conj = p["conj"]
    n = len(dates) + (1 if conj else 0)
    h = 32 + 15 * n
    x0, y0 = x - CW / 2, y - h / 2
    rouge = p["t"]
    st = RED if rouge else INK
    fill = "#f6e1d3" if rouge else PAPER
    o = [f'<g><title>{E(p["nom"] + " — " + " · ".join(n.lstrip("~") for n in p["notes"]))}</title>']
    # cartouche à rouleaux
    o.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{CW}" height="{h}" fill="{fill}" stroke="{st}" stroke-width="1.5"/>')
    o.append(f'<rect x="{x0 + 4:.1f}" y="{y0 + 4:.1f}" width="{CW - 8}" height="{h - 8}" fill="none" stroke="{st}" stroke-width="0.6"/>')
    for sx in (x0, x0 + CW):
        o.append(f'<ellipse cx="{sx:.1f}" cy="{y:.1f}" rx="6" ry="{h/2 + 3:.1f}" fill="{fill}" stroke="{st}" stroke-width="1.4"/>'
                 f'<path d="M{sx:.1f},{y0 - 1:.1f} q{-4 if sx == x0 else 4},5 0,9" fill="none" stroke="{st}" stroke-width="1"/>'
                 f'<path d="M{sx:.1f},{y0 + h + 1:.1f} q{-4 if sx == x0 else 4},-5 0,-9" fill="none" stroke="{st}" stroke-width="1"/>')
    fs = fit(nom, 19, 128 if p['fait'] else 146, 0.5)
    yy = y0 + 22
    o.append(f'<text x="{x:.1f}" y="{yy:.1f}" class="nm" style="font-size:{fs:.1f}px" fill="{st}">{E(nom)}</text>')
    for l in dates:
        yy += 15
        o.append(f'<text x="{x:.1f}" y="{yy:.1f}" class="dt" style="font-size:{fit(l, 13.5, 150, 0.47):.1f}px" fill="{st}">{E(l)}</text>')
    if conj:
        yy += 15
        o.append(f'<text x="{x:.1f}" y="{yy:.1f}" class="sp" style="font-size:{fit(conj, 13.5, 150, 0.47):.1f}px" fill="{st}">{E(conj)}</text>')
    if p["fait"]:
        o.append(f'<circle cx="{x0 + CW - 11:.1f}" cy="{y0 + 11:.1f}" r="4.6" fill="{RED}"/>')
    o.append("</g>")
    return "".join(o), (x0 - 7, y0 - 3, x0 + CW + 7, y0 + h + 3), h


def branche(pts, w):
    d = bez(pts)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 2.6:.1f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{PAPER}" stroke-width="{w:.1f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.7" stroke-dasharray="7 5 3 6" opacity=".8"/>')


def construire():
    cartes, rects, hauts = {}, [], {}
    for pid, p in P.items():
        svg, r, h = carte(p)
        cartes[pid], hauts[pid] = svg, h
        rects.append(r)
    parents_solides = {b for a, b, pr in LIENS if pr in "af"}
    o_br, o_lab, echant = [], [], []

    def echantillonne(pts, n=None):
        L = math.dist(pts[0], pts[3])
        for i in range(int(L / 20) + 1):
            echant.append(cubic(*pts, i / max(1, int(L / 20))))

    for a, b, pr in LIENS:
        (xa, ya), (xb, yb) = pos(a), pos(b)
        ha, hb = hauts[a], hauts[b]
        if a in DIRECT and b in DIRECT:
            lab = ETIQ.get((a, b))
            if lab:
                my = (ya + yb) / 2
                gauche = (a, b) in (("maurice", "jc"),)
                o_lab.append(f'<text x="{cx(my) + (-1 if gauche else 1) * (hw(my) + 12):.1f}" y="{my + 5:.1f}" class="lab" text-anchor="{"end" if gauche else "start"}">{E(lab)}</text>')
            continue
        if pr == "frere":
            o_br.append(f'<path d="M{xa + CW/2 + 6:.1f},{ya:.1f} H{xb - CW/2 - 6:.1f}" stroke="{INK}" stroke-width="1.6"/>')
            o_lab.append(f'<text x="{(xa + xb)/2:.1f}" y="{ya - 7:.1f}" class="lab" text-anchor="middle">{E(ETIQ[(a, b)])}</text>')
            continue
        sens = 1 if xb > xa else -1
        if a in DIRECT:
            sy = ya - RY * 0.45
            s = (cx(sy) + sens * hw(sy) * 0.5, sy)
        else:
            s = (xa, ya - ha / 2)
        e = (xb, yb + hb / 2)
        if a in DIRECT:
            pts = (s, (s[0] + (e[0] - s[0]) * 0.55, s[1] - 6), (e[0], e[1] + RY * 0.42), e)
        else:
            pts = (s, (s[0], s[1] - RY * 0.42), (e[0], e[1] + RY * 0.42), e)
        if pr in "hg":
            o_br.append(f'<path d="{bez(pts)}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-dasharray="0.5 7" stroke-linecap="round"/>')
            m = cubic(*pts, {("george_m", "anthony"): .18, ("anthony", "patrick_m"): .62}.get((a, b), .5))
            lab = ETIQ.get((a, b), "?")
            o_lab.append(f'<text x="{m[0] + 8:.1f}" y="{m[1] + 4:.1f}" class="lab">{E(lab)}</text>')
        else:
            prof = 0 if a in DIRECT else 1
            o_br.append(branche(pts, [11, 6.5][prof]))
            echantillonne(pts)
    # rameaux coupés : personnes sans parent prouvé ni transmis
    for pid in P:
        if pid == "william1" or pid in parents_solides:
            continue
        x, y = pos(pid)
        yb = y + hauts[pid] / 2
        pts = ((x, yb), (x, yb + 18), (x - 10, yb + 26), (x - 14, yb + 38))
        o_br.append(branche(pts, 5) + f'<ellipse cx="{x - 14:.1f}" cy="{yb + 39:.1f}" rx="4.2" ry="2.6" fill="{PAPER}" stroke="{INK}" stroke-width="1.2" transform="rotate(-35 {x - 14:.1f} {yb + 39:.1f})"/>')
        echantillonne(pts)

    # tronc
    yt = pos("engue")[1]
    ys = [SOL - i * 8 for i in range(int((SOL - yt) / 8) + 1)] + [yt]
    gauche = [(cx(y) - hw(y), y) for y in ys]
    droite = [(cx(y) + hw(y), y) for y in reversed(ys)]
    tronc = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in gauche + droite) + " Z"
    o_tr = [f'<path d="{tronc}" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>']
    for f in (-0.72, -0.45, -0.18, 0.1, 0.34, 0.52, 0.66, 0.78, 0.88):
        pts = " ".join(f"{cx(y) + f * hw(y) + 1.6 * math.sin(y / 41 + f * 7):.1f},{y:.1f}" for y in ys[::2])
        da = " ".join(str(R.randint(14, 60)) + " " + str(R.randint(4, 12)) for _ in range(4))
        o_tr.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="{0.7 if f < 0.5 else 1.0}" stroke-dasharray="{da}"/>')
    for y in ys[::3]:
        echant.append((cx(y) - hw(y) - 6, y)); echant.append((cx(y) + hw(y) + 6, y))
    # racines
    for dx, w in ((-150, 9), (-80, 11), (-30, 7), (40, 8), (95, 11), (165, 8)):
        b0 = (CX + dx * 0.22, SOL - 30)
        pts = (b0, (CX + dx * 0.5, SOL - 4), (CX + dx * 0.9, SOL + 2), (CX + dx * 1.25, SOL + 18 + abs(dx) / 14))
        o_tr.append(branche(pts, w))

    # rameaux d'ornement le long du tronc (sans personne), pour la silhouette de l'arbre
    for i, (r, side, L) in enumerate([(0.55, 1, 230), (1.0, -1, 200), (2.5, 1, 260), (2.55, -1, 300), (3.55, -1, 300), (4.5, 1, 330),
                                      (5.55, -1, 260), (6.5, -1, 360), (7.6, 1, 380), (8.5, -1, 400), (8.55, 1, 420), (9.5, -1, 380),
                                      (17.6, -1, 210), (18.5, 1, 220), (18.6, -1, 190)]):
        sy = rowy(r)
        s0 = (cx(sy) + side * hw(sy) * 0.4, sy)
        e = (s0[0] + side * L, sy - L * 0.32)
        pts = (s0, (s0[0] + side * L * 0.35, sy + 10), (e[0] - side * L * 0.25, e[1] + 30), e)
        o_br.append(branche(pts, 7 if L > 300 else 5.5))
        echantillonne(pts)
        echant.extend([(e[0] + R.uniform(-40, 40), e[1] + R.uniform(-40, 30)) for _ in range(4)])
    # rameaux autour des cartouches du haut de l'arbre
    for pid in P:
        if LA[pid][1] < 9.5 or pid == "engue":
            continue
        x, y = pos(pid)
        for side in (-1, 1):
            if R.random() < .25:
                continue
            s0 = (x + side * (CW / 2 - 10), y + hauts[pid] / 2 - 4)
            L = R.uniform(70, 120)
            e = (min(W - 150, max(150, s0[0] + side * L)), s0[1] + R.uniform(-25, 20))
            pts = (s0, (s0[0] + side * L * .3, s0[1] + 22), (e[0] - side * L * .3, e[1] + 12), e)
            o_br.append(branche(pts, 4))
            echantillonne(pts)
            echant.extend([(e[0] + R.uniform(-20, 20), e[1] + R.uniform(-20, 20)) for _ in range(3)])
    # brindilles sur chaque branche
    for (x, y) in list(echant)[::4]:
        a = math.radians(R.uniform(-150, -30))
        L = R.uniform(35, 70)
        e = (x + L * math.cos(a), y + L * math.sin(a))
        if dans(*e, rects, 6):
            continue
        o_br.append(f'<path d="M{x:.1f},{y:.1f} Q{(x + e[0]) / 2 + 8:.1f},{(y + e[1]) / 2:.1f} {e[0]:.1f},{e[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        echant.append(e)

    # feuillage
    defs_feuille = (f'<g id="f"><path d="M0,0 C6,-5 6,-14 0,-20 C-6,-14 -6,-5 0,0Z" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>'
                    f'<path d="M0,-2 V-15" stroke="{INK}" stroke-width=".7"/></g>'
                    f'<g id="tf"><use href="#f" transform="rotate(-48)"/><use href="#f" transform="rotate(48)"/><use href="#f"/>'
                    f'<path d="M0,0 v7" stroke="{INK}" stroke-width="1.1"/></g>')
    o_f = []
    ecart = lambda x, y: abs(x - cx(y)) < hw(y) + 6 and y > yt - 10
    for (x, y) in echant:
        for _ in range(3):
            fx, fy = x + R.uniform(-34, 34), y + R.uniform(-34, 30)
            if dans(fx, fy, rects, 10) or ecart(fx, fy) or fy > SOL - 60 or not 110 < fx < W - 110:
                continue
            o_f.append(f'<use href="#tf" transform="translate({fx:.1f},{fy:.1f}) rotate({R.uniform(-70, 70):.0f}) scale({R.uniform(.8, 1.15):.2f})"/>')
            if R.random() < 0.06:
                o_f.append(f'<circle cx="{fx + 9:.1f}" cy="{fy + 4:.1f}" r="3.4" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')

    # sol, herbes, collines
    o_sol = [f'<path d="M70,{SOL + 30} C400,{SOL - 20} 650,{SOL + 10} {CX},{SOL} S1600,{SOL - 25} {W - 70},{SOL + 25}" fill="none" stroke="{INK}" stroke-width="1.8"/>',
             f'<path d="M70,{SOL - 10} C300,{SOL - 70} 520,{SOL - 40} 700,{SOL - 15}" fill="none" stroke="{INK}" stroke-width="1"/>',
             f'<path d="M1320,{SOL - 12} C1500,{SOL - 60} 1700,{SOL - 70} {W - 70},{SOL - 5}" fill="none" stroke="{INK}" stroke-width="1"/>']
    for i in range(170):
        gx = R.uniform(80, W - 80)
        gy = SOL + 8 + 12 * math.sin(gx / 260) + R.uniform(-6, 18)
        hh = R.uniform(7, 18)
        o_sol.append(f'<path d="M{gx:.1f},{gy:.1f} q{R.uniform(-4, 4):.1f},{-hh/2:.1f} {R.uniform(-6, 6):.1f},{-hh:.1f} M{gx + 3:.1f},{gy:.1f} q2,-5 6,-9" fill="none" stroke="{INK}" stroke-width=".9"/>')

    # écu, couronne de feuilles, titre
    ecu_svg, eh = ecu(CX, 192, 112, "grave", "g")
    o_ecu = []
    for side in (-1, 1):
        for i in range(13):
            phi = math.radians(28 + i * 10.5)
            fx, fy = CX + side * 90 * math.sin(phi), 262 + 88 * math.cos(phi)
            alpha = math.degrees(math.atan2(side * math.cos(phi), math.sin(phi)))
            o_ecu.append(f'<use href="#f" transform="translate({fx:.1f},{fy:.1f}) rotate({alpha:.0f}) scale(1.2)"/>')
            o_ecu.append(f'<use href="#f" transform="translate({fx:.1f},{fy:.1f}) rotate({alpha + side * 55:.0f}) scale(.9)"/>')
    titre = (f'<text x="{CX}" y="118" class="ti" text-anchor="middle">{E(X["titre"].upper())}</text>'
             f'<text x="{CX}" y="152" class="st" text-anchor="middle">{E(X["sous_titre"])}</text>')

    # pied : devise, légende, note
    ry0 = 2690
    devise = (f'<path d="M{CX - 230},{ry0 - 20} Q{CX},{ry0 - 42} {CX + 230},{ry0 - 20} L{CX + 230},{ry0 + 18} Q{CX},{ry0 - 4} {CX - 230},{ry0 + 18} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>'
              f'<path d="M{CX - 230},{ry0 - 12} l-46,4 18,18 -18,18 58,-6 Z M{CX + 230},{ry0 - 12} l46,4 -18,18 18,18 -58,-6 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>'
              f'<path id="dv" d="M{CX - 200},{ry0 + 6} Q{CX},{ry0 - 18} {CX + 200},{ry0 + 6}" fill="none"/>'
              f'<text class="dv"><textPath href="#dv" startOffset="50%" text-anchor="middle">HAUT ET BON</textPath></text>')
    leg = (f'<g transform="translate(110,2640)"><text class="lg" x="0" y="0"><tspan fill="{RED}">{E(X["rouge"])}</tspan>{E(X["rouge2"])}</text>'
           f'<circle cx="6" cy="22" r="4.6" fill="{RED}"/><text class="lg" x="18" y="27">{E(X["point"])}</text>'
           f'<path d="M0,48 H40" stroke="{INK}" stroke-width="2.2" stroke-dasharray="0.5 7" stroke-linecap="round"/><text class="lg" x="50" y="53">{E(X["suppose"])}</text>'
           f'<path d="M210,40 q0,10 -8,16" stroke="{INK}" stroke-width="5" fill="none"/><ellipse cx="201" cy="57" rx="4" ry="2.5" fill="{PAPER}" stroke="{INK}"/><text class="lg" x="220" y="53">{E(X["coupe"])}</text>'
           f'<text class="lg" x="0" y="80">{E(X["tronc"])}</text></g>')
    note = (f'<text class="lg" x="{W - 110}" y="2650" text-anchor="end">{E(X["etat"])}</text>'
            f'<text class="lg" x="{W - 110}" y="2676" text-anchor="end">{E(X["compte"].format(n=len(P), r=sum(p["t"] for p in P.values())))}</text>')

    css = f"""
    .nm{{font-family:'IM Fell English',Georgia,serif;font-style:italic;text-anchor:middle}}
    .dt,.sp{{font-family:'IM Fell English',Georgia,serif;text-anchor:middle}}
    .sp{{font-style:italic}}
    .lab{{font:italic 14px 'IM Fell English',Georgia,serif;fill:{INK};paint-order:stroke;stroke:{PAPER};stroke-width:6px;stroke-linejoin:round}}
    .ti{{font:italic 46px 'IM Fell English',Georgia,serif;letter-spacing:4px;fill:{INK}}}
    .st{{font:italic 22px 'IM Fell English',Georgia,serif;fill:{INK}}}
    .dv{{font:28px 'IM Fell English SC',Georgia,serif;letter-spacing:6px;fill:{INK}}}
    .lg{{font:italic 17px 'IM Fell English',Georgia,serif;fill:{INK}}}
    """
    papier = ('<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="3" seed="3"/>'
              '<feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.35  0 0 0 0 0.2  0 0 0 0.16 0"/></filter>'
              '<radialGradient id="vg" cx="50%" cy="50%" r="75%"><stop offset="60%" stop-color="#f2ead6" stop-opacity="0"/><stop offset="100%" stop-color="#c9b48a" stop-opacity=".55"/></radialGradient>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
           f'<defs>{defs_feuille}{papier}<style>{css}</style></defs>'
           f'<rect width="{W}" height="{H}" fill="{PAPER}"/>'
           + "".join(o_sol) + "".join(o_tr) + "".join(o_br) + "".join(o_f) + "".join(cartes.values()) + "".join(o_lab)
           + ecu_svg + "".join(o_ecu) + titre + devise + leg + note
           + f'<rect width="{W}" height="{H}" fill="url(#vg)"/><rect class="grain" width="{W}" height="{H}" filter="url(#grain)"/>'
           + f'<rect x="38" y="38" width="{W - 76}" height="{H - 76}" fill="none" stroke="{INK}" stroke-width="4"/>'
           + f'<rect x="52" y="52" width="{W - 104}" height="{H - 104}" fill="none" stroke="{INK}" stroke-width="1.2"/>'
           + "</svg>")
    return svg, W, H



def page():
    svg, w, h = construire()
    trouv = re.search(r'<section class="trouv">.*?</section>', ANCIENNE, re.S).group(0)
    pied = re.search(r'<footer>.*?</footer>', ANCIENNE, re.S).group(0)
    pied = pied.replace("la plupart des liens en tirets", "la plupart des liens").replace("most dashed links", "most links")
    return f"""<!DOCTYPE html>
<html lang="{X['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(X['page'])}</title>
<meta name="claude:search" content="{E(X['desc'])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=IM+Fell+English+SC&display=block" rel="stylesheet">
<style>
:root{{color-scheme:light}}
html,body{{margin:0;background:#e4dccb;color:{INK};font:18px/1.5 'IM Fell English',Georgia,serif}}
.affiche{{max-width:1500px;margin:0 auto;padding:18px 2vw 0}}
.affiche svg{{display:block;width:100%;height:auto;box-shadow:0 4px 28px rgba(60,40,15,.25)}}
.texte{{max-width:1100px;margin:0 auto;padding:30px 5vw 40px}}
.texte h2{{font:400 30px 'IM Fell English SC',Georgia,serif;margin:0 0 10px}}
.texte ol{{columns:2 380px;column-gap:44px;padding-left:22px;margin:0}}
.texte li{{break-inside:avoid;margin:0 0 10px}}
.texte b{{color:{RED};font-weight:400;font-style:italic}}
footer{{color:#5b5142;font-size:16px;margin-top:22px}}footer a{{color:{RED}}}
@media print{{
 @page{{size:594mm 841mm;margin:0}}
 *{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
 html,body{{background:{PAPER}}}
 .affiche{{max-width:none;padding:0}}.affiche svg{{width:594mm;height:841mm;box-shadow:none}}
 .grain,.texte{{display:none}}
}}
</style></head><body>
<div class="affiche">{svg}</div>
<div class="texte">{trouv.replace(' class="t"', '')}{pied}</div>
</body></html>"""


if __name__ == "__main__":
    racine = os.path.dirname(ICI)
    if EN:
        sortie, pdf = os.path.join(racine, "en", "arbre-en.html"), os.path.join(racine, "en", "St-Leger-Family-Tree.pdf")
    else:
        sortie, pdf = os.path.join(ICI, "arbre.html"), os.path.join(ICI, "Arbre-St-Leger.pdf")
    open(sortie, "w", encoding="utf-8").write(page())
    print("écrit", sortie, len(P), "personnes")
    if "--pdf" in sys.argv:
        chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                        f"--print-to-pdf={pdf}", "file://" + sortie], check=True, capture_output=True)
        print("écrit", pdf)
