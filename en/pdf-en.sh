#!/usr/bin/env bash
# Versions anglaises : met en page les documents de en/ (PDF) et les copie dans « English version » sur le Bureau.
# À relancer après modification d'un .en.md. Le journal anglais : LANGUE=en ./journal.sh ; la carte : python3 en/carte-en.py.
set -euo pipefail
REPO="$(git rev-parse --show-toplevel)"
BUREAU="$HOME/Desktop/RECHERCHE ST LEGER /Recherches St leger/English version"
mkdir -p "$BUREAU"
export LANGUE=en BASE="$REPO/en" BANDEAU="ST LEGER RESEARCH · OCTOBER 2026" ALT="Arms of the de Saint Léger family: azure fretty argent, a chief or"
SRC="$REPO/en/RAPPORT-1597-1746.en.md" OUT="$REPO/en/The-St-Legers-of-Tullaghanbrogue-1597-1746.en.pdf" \
  TITRE="The St. Legers of Tullaghanbrogue" SOUS_TITRE="From Cromwell to France, 1597–1746" "$REPO/pdf.sh"
SRC="$REPO/en/SYNTHESE.en.md" OUT="$REPO/en/Grove-Tullaghanbrogue-St-Leger.en.pdf" \
  TITRE="Grove / Tullaghanbrogue" SOUS_TITRE="The St Leger manor and the 1607 estate" "$REPO/pdf.sh"
cp "$REPO/en/The-St-Legers-of-Tullaghanbrogue-1597-1746.en.pdf" "$BUREAU/1 - The St Legers of Tullaghanbrogue (report).pdf"
cp "$REPO/en/Grove-Tullaghanbrogue-St-Leger.en.pdf" "$BUREAU/2 - Grove Tullaghanbrogue, summary and the 1607 estate.pdf"
LANGUE=en "$REPO/domaine-1607/pdf.sh"
LANGUE=en "$REPO/journal.sh"
