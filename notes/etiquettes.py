"""Colore les étiquettes de certitude d'un rapport (HTML produit par marked).

[FAIT] vert, [FAIT, index] vert d'eau, [À VÉRIFIER] ambre, [HYPOTHÈSE] violet.
Usage : python3 etiquettes.py fichier.html [pdf|docx]
  pdf  : classes CSS (styles définis dans notes/pdf.sh)
  docx : styles en ligne (textutil ne garde que ceux-là)
"""
import re
import sys

COULEURS = {
    'fait': ('#1e6b3a', '#dcf2e3'),
    'index': ('#0f6466', '#d8f0ef'),
    'verif': ('#8a5300', '#fdecc8'),
    'hyp': ('#6a2c91', '#efe2f7'),
}


def classe(texte):
    t = texte.upper()
    if t.startswith('FAIT'):
        return 'index' if 'INDEX' in t or 'FICHE' in t or 'CATALOGUE' in t else 'fait'
    if t.startswith('À VÉRIFIER') or t.startswith('A VÉRIFIER'):
        return 'verif'
    if t.startswith('HYPOTH'):
        return 'hyp'
    return None


def remplace(html, mode):
    def f(m):
        c = classe(m.group(1))
        if not c:
            return m.group(0)
        if mode == 'docx':
            fg, bg = COULEURS[c]
            return (f'<span style="color:{fg};background-color:{bg};font-weight:bold;'
                    f'font-family:Helvetica,Arial,sans-serif;font-size:8.5pt">&nbsp;{m.group(1)}&nbsp;</span>')
        return f'<span class="tag tag-{c}">{m.group(1)}</span>'
    return re.sub(r'\[((?:FAIT|À VÉRIFIER|A VÉRIFIER|HYPOTH)[^\]<]{0,60})\]', f, html)


if __name__ == '__main__':
    p = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else 'pdf'
    s = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(remplace(s, mode))
