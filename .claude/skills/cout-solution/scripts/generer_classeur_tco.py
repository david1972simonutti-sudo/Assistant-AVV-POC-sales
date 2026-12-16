#!/usr/bin/env python3
"""Génère le classeur de coût complet (TCO) d'une opportunité.

Le classeur reprend les postes du catalogue filtrés par archétype, les coûts unitaires
du référentiel en vigueur, et calcule par formules le coût complet sur trois scénarios
(bas, central, haut). Aucune valeur n'est inventée : toutes les quantités et les coûts
sans source restent vides.

Usage :
  python generer_classeur_tco.py --opportunite 2027-ACME-DATA --archetypes SaaS,IA \
      --annees 3 --sortie opportunites/2027-ACME-DATA/livrables/avv/tco-2027-ACME-DATA.xlsx
  Option : --couts-unitaires <fichier.csv> (sinon : le plus récent dont la date d'effet est passée)
"""
import argparse
import csv
import datetime as dt
import glob
import os
import re
import sys

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ICI = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(ICI)
RACINE = os.path.abspath(os.path.join(SKILL, "..", "..", ".."))
CATALOGUE = os.path.join(SKILL, "postes-de-couts.csv")
DOSSIER_CU = os.path.join(RACINE, "referentiel", "couts-unitaires")

ARCHETYPES = {"SaaS", "IA", "INT", "ONP"}
SCENARIOS = ["Bas", "Central", "Haut"]
NB_POSTES_SPECIFIQUES = 10
NB_LIGNES_LIBRES = 15
NB_CU_LIBRES = 15

POLICE = "Arial"
F_NORMAL = Font(name=POLICE, size=10)
F_TITRE = Font(name=POLICE, size=14, bold=True)
F_ENTETE = Font(name=POLICE, size=10, bold=True, color="FFFFFF")
F_GRAS = Font(name=POLICE, size=10, bold=True)
F_SAISIE = Font(name=POLICE, size=10, color="0000FF")
F_LIEN = Font(name=POLICE, size=10, color="008000")
REMPLI_ENTETE = PatternFill("solid", fgColor="1F3864")
REMPLI_SAISIE = PatternFill("solid", fgColor="FFFF00")
REMPLI_TOTAL = PatternFill("solid", fgColor="D9E1F2")
BORD = Border(*(Side(style="thin", color="BFBFBF"),) * 4)
FMT_MONTANT = '#,##0;(#,##0);"-"'
FMT_QTE = '#,##0.##;(#,##0.##);"-"'


def lire_catalogue():
    with open(CATALOGUE, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def lire_couts_unitaires(chemin):
    meta, lignes = {}, []
    with open(chemin, encoding="utf-8-sig") as f:
        for ligne in f:
            if ligne.startswith("#"):
                cle, _, val = ligne[1:].partition(":")
                meta[cle.strip()] = val.strip()
            else:
                lignes.append(ligne)
    return meta, list(csv.DictReader(lignes, delimiter=";"))


def trouver_couts_unitaires():
    """Le plus récent dont la date d'effet est passée ; une version validée est préférée."""
    candidats = []
    for chemin in glob.glob(os.path.join(DOSSIER_CU, "couts-unitaires-*.csv")):
        m = re.search(r"couts-unitaires-(\d{4}-\d{2}-\d{2})-v(\d+)\.csv$", chemin)
        if not m or dt.date.fromisoformat(m.group(1)) > dt.date.today():
            continue
        meta, _ = lire_couts_unitaires(chemin)
        candidats.append((meta.get("statut") == "validée", m.group(1), int(m.group(2)), chemin))
    if not candidats:
        sys.exit(f"Aucun référentiel de coûts unitaires dans {DOSSIER_CU}")
    return max(candidats)[3]


def entete(ws, ligne, titres, largeurs=None):
    for i, t in enumerate(titres, 1):
        c = ws.cell(row=ligne, column=i, value=t)
        c.font, c.fill, c.border = F_ENTETE, REMPLI_ENTETE, BORD
        c.alignment = Alignment(wrap_text=True, vertical="center")
    if largeurs:
        for i, l in enumerate(largeurs, 1):
            ws.column_dimensions[get_column_letter(i)].width = l
    ws.freeze_panes = ws.cell(row=ligne + 1, column=1)


def cellule(ws, ref, valeur=None, police=F_NORMAL, fmt=None, saisie=False):
    c = ws[ref]
    if valeur is not None:
        c.value = valeur
    c.font = F_SAISIE if saisie else police
    if saisie:
        c.fill = REMPLI_SAISIE
    if fmt:
        c.number_format = fmt
    c.border = BORD
    return c


def construire(args):
    archetypes = {a.strip() for a in args.archetypes.split(",") if a.strip()}
    inconnus = archetypes - ARCHETYPES
    if inconnus:
        sys.exit(f"Archétype(s) inconnu(s) : {', '.join(sorted(inconnus))}. Valeurs : {', '.join(sorted(ARCHETYPES))}")
    if not 1 <= args.annees <= 10:
        sys.exit("--annees doit être compris entre 1 et 10")

    catalogue = [
        p for p in lire_catalogue()
        if {s.strip() for s in p["solutions"].split(",")} & (archetypes | {"TOUS"})
    ]
    chemin_cu = args.couts_unitaires or trouver_couts_unitaires()
    meta_cu, couts_unitaires = lire_couts_unitaires(chemin_cu)

    wb = Workbook()
    n = args.annees
    periodes = ["Build (année 0)"] + [f"Run année {i}" for i in range(1, n + 1)] + ["Fin de vie"]

    # ---------- Lisez-moi ----------
    ws = wb.active
    ws.title = "Lisez-moi"
    ws.column_dimensions["A"].width = 110
    textes = [
        (f"Coût complet (TCO) – {args.opportunite}", F_TITRE),
        ("Document INTERNE – ne pas transmettre au client.", F_GRAS),
        ("", None),
        ("Méthode : skill cout-solution (.claude/skills/cout-solution/SKILL.md).", None),
        (f"Archétypes retenus : {', '.join(sorted(archetypes))} – durée : {n} an(s) de run.", None),
        (f"Coûts unitaires : {os.path.basename(chemin_cu)} – version {meta_cu.get('version', '?')}, "
         f"date d'effet {meta_cu.get('date_effet', '?')}, statut {meta_cu.get('statut', '?')}.", None),
        (f"Généré le {dt.date.today().isoformat()}.", None),
        ("", None),
        ("Étapes", F_GRAS),
        ("1. Postes : pour chaque poste, choisir Retenu / Exclu / Porté par le client et écrire le motif. "
         "Compléter les lignes S-nn pour les postes propres à la solution.", None),
        ("2. Coûts unitaires : vérifier les valeurs reprises du référentiel, compléter les vides avec une source et une date.", None),
        ("3. Saisie Central : une ligne par coût. Indiquer le poste, le libellé, le code de coût unitaire "
         "(ou un coût saisi avec sa source), puis les quantités par période.", None),
        ("4. Saisie Bas et Saisie Haut : seules les quantités changent ; le reste est repris de Saisie Central.", None),
        ("5. Synthèse : lire les totaux, la part fixe et variable, et le coût par unité de l'inducteur principal.", None),
        ("", None),
        ("Légende", F_GRAS),
        ("Fond jaune, texte bleu : cellule à remplir. Texte noir : formule. Texte vert : reprise d'une autre feuille.", None),
        ("Seuls les postes « Retenu » entrent dans les totaux.", None),
        ("Aucune valeur n'est pré-remplie : une valeur sans source reste vide (règle n°1 de CLAUDE.md).", None),
        ("Exemple de format d'une ligne de saisie : poste P-03 ; libellé « Réalisation lot 1 » ; code CJM-DEV ; "
         "quantité en jours dans la colonne Build ; source « estimation du chef de projet, compte rendu du JJ/MM ».", None),
    ]
    for i, (t, f) in enumerate(textes, 1):
        c = ws.cell(row=i, column=1, value=t)
        c.font = f or F_NORMAL
        c.alignment = Alignment(wrap_text=True)

    # ---------- Postes ----------
    wp = wb.create_sheet("Postes")
    cols_p = ["ID", "Famille (TBM)", "Domaine", "Poste", "Description", "Phase", "Inducteur", "Unité",
              "Nature", "Fréquence", "CapEx / OpEx", "Affectation", "Fournit la valeur", "Valide",
              "Remarques", "Décision", "Motif ou preuve"]
    entete(wp, 1, cols_p, [7, 16, 12, 30, 40, 11, 36, 18, 13, 14, 14, 16, 18, 22, 40, 20, 36])
    cles = ["id", "famille", "domaine", "poste", "description", "phase", "inducteur", "unite", "nature",
            "frequence", "capex_opex", "affectation", "fournit_valeur", "valide", "remarques"]
    lignes_postes = len(catalogue) + NB_POSTES_SPECIFIQUES
    for i, p in enumerate(catalogue, 2):
        for j, k in enumerate(cles, 1):
            c = wp.cell(row=i, column=j, value=p[k] or None)
            c.font, c.border = F_NORMAL, BORD
    for k in range(NB_POSTES_SPECIFIQUES):
        r = len(catalogue) + 2 + k
        wp.cell(row=r, column=1, value=f"S-{k + 1:02d}").font = F_NORMAL
        for j in range(2, 16):
            cellule(wp, f"{get_column_letter(j)}{r}", saisie=True)
    der_p = lignes_postes + 1
    for r in range(2, der_p + 1):
        cellule(wp, f"P{r}", saisie=True)
        cellule(wp, f"Q{r}", saisie=True)
    dv_dec = DataValidation(type="list", formula1='"Retenu,Exclu,Porté par le client"', allow_blank=True)
    dv_nat = DataValidation(type="list", formula1='"Fixe,Variable,Semi-variable"', allow_blank=True)
    wp.add_data_validation(dv_dec)
    wp.add_data_validation(dv_nat)
    dv_dec.add(f"P2:P{der_p}")
    dv_nat.add(f"I{len(catalogue) + 2}:I{der_p}")

    # ---------- Coûts unitaires ----------
    wc = wb.create_sheet("Coûts unitaires")
    cols_c = ["Code", "Catégorie", "Libellé", "Postes", "Unité", "Valeur (HT)", "Type de source", "Source",
              "Fournisseur / offre", "Date de relevé", "Remarques"]
    entete(wc, 1, cols_c, [14, 12, 42, 16, 18, 14, 20, 30, 30, 14, 44])
    cles_c = ["code", "categorie", "libelle", "postes", "unite", "valeur", "type_source", "source",
              "fournisseur_offre", "date_releve", "remarques"]
    for i, cu in enumerate(couts_unitaires, 2):
        for j, k in enumerate(cles_c, 1):
            v = (cu.get(k) or "").strip() or None
            if k == "valeur" and v:
                v = float(v.replace(",", "."))
            saisie = k in ("valeur", "source", "date_releve", "fournisseur_offre") and v is None
            c = cellule(wc, f"{get_column_letter(j)}{i}", v, saisie=saisie,
                        fmt="#,##0.0000" if k == "valeur" else None)
    der_c = len(couts_unitaires) + 1 + NB_CU_LIBRES
    for r in range(len(couts_unitaires) + 2, der_c + 1):
        for j in range(1, 12):
            cellule(wc, f"{get_column_letter(j)}{r}", saisie=True, fmt="#,##0.0000" if j == 6 else None)

    # ---------- Saisies ----------
    nb_lignes = len(catalogue) + NB_LIGNES_LIBRES
    premiere, derniere = 2, len(catalogue) + NB_LIGNES_LIBRES + 1
    col_q0 = 9  # première colonne de quantité
    col_c0 = col_q0 + len(periodes)  # première colonne de coût
    col_tot = col_c0 + len(periodes)
    cols_s = (["ID poste", "Poste", "Libellé de la ligne", "Code coût unitaire", "Coût unitaire saisi",
               "Source du coût saisi", "Coût unitaire retenu", "Nature"]
              + [f"Qté – {p}" for p in periodes] + [f"Coût – {p}" for p in periodes]
              + ["Total", "Hypothèse / source des quantités", "Décision du poste", "Famille (TBM)",
                  "Périodes saisies"])
    rng_p = f"Postes!$A$2:$A${der_p}"
    for sc in SCENARIOS:
        wsx = wb.create_sheet(f"Saisie {sc}")
        entete(wsx, 1, cols_s, [9, 28, 30, 14, 12, 24, 13, 13] + [11] * len(periodes)
               + [13] * len(periodes) + [14, 36, 16, 18, 10])
        central = sc == "Central"
        for k in range(nb_lignes):
            r = premiere + k
            if central:
                pid = catalogue[k]["id"] if k < len(catalogue) else None
                cellule(wsx, f"A{r}", pid, saisie=pid is None)
                for col in "CDEF":
                    cellule(wsx, f"{col}{r}", saisie=True)
            else:
                for col in "ACDEF":
                    cellule(wsx, f"{col}{r}", f"=IF('Saisie Central'!{col}{r}=\"\",\"\",'Saisie Central'!{col}{r})",
                            police=F_LIEN)
            cellule(wsx, f"B{r}", f"=IF(A{r}=\"\",\"\",IFERROR(INDEX(Postes!$D$2:$D${der_p},MATCH(A{r},{rng_p},0)),\"ID inconnu\"))")
            cellule(wsx, f"G{r}",
                    f"=IF(E{r}<>\"\",E{r},IF(D{r}=\"\",\"\",IFERROR(INDEX('Coûts unitaires'!$F$2:$F${der_c},"
                    f"MATCH(D{r},'Coûts unitaires'!$A$2:$A${der_c},0)),\"Code inconnu\")))", fmt="#,##0.0000")
            cellule(wsx, f"H{r}", f"=IF(A{r}=\"\",\"\",IFERROR(INDEX(Postes!$I$2:$I${der_p},MATCH(A{r},{rng_p},0)),\"\"))")
            dec = get_column_letter(col_tot + 2)
            cellule(wsx, f"{dec}{r}", f"=IF(A{r}=\"\",\"\",IFERROR(INDEX(Postes!$P$2:$P${der_p},MATCH(A{r},{rng_p},0)),\"\"))")
            fam = get_column_letter(col_tot + 3)
            cellule(wsx, f"{fam}{r}", f"=IF(A{r}=\"\",\"\",IFERROR(INDEX(Postes!$B$2:$B${der_p},MATCH(A{r},{rng_p},0)),\"\"))")
            cellule(wsx, f"{get_column_letter(col_tot + 4)}{r}",
                    f"=COUNT({get_column_letter(col_q0)}{r}:{get_column_letter(col_c0 - 1)}{r})", fmt="0")
            for j in range(len(periodes)):
                q = get_column_letter(col_q0 + j)
                cellule(wsx, f"{q}{r}", saisie=True, fmt=FMT_QTE)
                cellule(wsx, f"{get_column_letter(col_c0 + j)}{r}",
                        f"=IF(AND({dec}{r}=\"Retenu\",ISNUMBER(G{r}),ISNUMBER({q}{r})),{q}{r}*G{r},0)", fmt=FMT_MONTANT)
            cellule(wsx, f"{get_column_letter(col_tot)}{r}",
                    f"=SUM({get_column_letter(col_c0)}{r}:{get_column_letter(col_tot - 1)}{r})", fmt=FMT_MONTANT)
            cellule(wsx, f"{get_column_letter(col_tot + 1)}{r}", saisie=True)
        rt = derniere + 1
        cellule(wsx, f"C{rt}", "Total", police=F_GRAS).fill = REMPLI_TOTAL
        for j in range(col_c0, col_tot + 1):
            L = get_column_letter(j)
            c = cellule(wsx, f"{L}{rt}", f"=SUM({L}{premiere}:{L}{derniere})", police=F_GRAS, fmt=FMT_MONTANT)
            c.fill = REMPLI_TOTAL
        wsx.cell(row=1, column=7).comment = Comment(
            "Coût saisi s'il est renseigné (source obligatoire en colonne F), sinon valeur du référentiel.", "cout-solution")

    # ---------- Synthèse ----------
    wsyn = wb.create_sheet("Synthèse", 1)
    wsyn.column_dimensions["A"].width = 46
    for L in "BCD":
        wsyn.column_dimensions[L].width = 18
    wsyn["A1"] = f"Synthèse du coût complet – {args.opportunite}"
    wsyn["A1"].font = F_TITRE
    wsyn["A2"] = "Montants HT, en " + (meta_cu.get("devise") or "[devise à préciser]") + ". Seuls les postes « Retenu » sont comptés."
    wsyn["A2"].font = F_NORMAL
    r0 = 4
    for j, t in enumerate(["Indicateur"] + SCENARIOS, 1):
        c = wsyn.cell(row=r0, column=j, value=t)
        c.font, c.fill, c.border = F_ENTETE, REMPLI_ENTETE, BORD
    ligne = r0 + 1
    rd = f"{premiere}:{derniere}"
    reperes = {}

    def ecrire(libelle, formule_par_sc, fmt=FMT_MONTANT, gras=False, cle=None):
        nonlocal ligne
        cellule(wsyn, f"A{ligne}", libelle, police=F_GRAS if gras else F_NORMAL)
        for j, sc in enumerate(SCENARIOS):
            c = cellule(wsyn, f"{get_column_letter(2 + j)}{ligne}", formule_par_sc(sc, get_column_letter(2 + j)),
                        police=F_GRAS if gras else F_NORMAL, fmt=fmt)
            if gras:
                c.fill = REMPLI_TOTAL
        if cle:
            reperes[cle] = ligne
        ligne += 1

    for j, p in enumerate(periodes):
        L = get_column_letter(col_c0 + j)
        ecrire(f"Coût – {p}", lambda sc, _c, L=L: f"='Saisie {sc}'!{L}{derniere + 1}")
    T = get_column_letter(col_tot)
    ecrire(f"Coût complet sur la durée ({n} an(s) de run)", lambda sc, _c: f"='Saisie {sc}'!{T}{derniere + 1}",
           gras=True, cle="total")
    ecrire("dont part fixe", lambda sc, _c: f"=SUMIFS('Saisie {sc}'!{T}{premiere}:{T}{derniere},'Saisie {sc}'!H{premiere}:H{derniere},\"Fixe\")",
           cle="fixe")
    ecrire("dont part semi-variable", lambda sc, _c: f"=SUMIFS('Saisie {sc}'!{T}{premiere}:{T}{derniere},'Saisie {sc}'!H{premiere}:H{derniere},\"Semi-variable\")")
    ecrire("dont part variable", lambda sc, _c: f"=SUMIFS('Saisie {sc}'!{T}{premiere}:{T}{derniere},'Saisie {sc}'!H{premiere}:H{derniere},\"Variable\")")
    ecrire("Part fixe (% du total)",
           lambda sc, c: f"=IF({c}{reperes['total']}=0,0,{c}{reperes['fixe']}/{c}{reperes['total']})", fmt='0.0%;-0.0%;"-"')
    ligne += 1
    cellule(wsyn, f"A{ligne}", "Inducteur principal (à nommer)", police=F_GRAS)
    cellule(wsyn, f"B{ligne}", saisie=True)
    wsyn.merge_cells(f"B{ligne}:D{ligne}")
    ligne += 1
    cellule(wsyn, f"A{ligne}", "Volume total de l'inducteur sur la durée")
    for j in range(3):
        cellule(wsyn, f"{get_column_letter(2 + j)}{ligne}", saisie=True, fmt=FMT_QTE)
    lv = ligne
    ligne += 1
    ecrire("Coût complet par unité de l'inducteur",
           lambda sc, c: f"=IF(OR({c}{lv}=\"\",{c}{lv}=0),\"[volume à saisir]\",{c}{reperes['total']}/{c}{lv})",
           fmt="#,##0.00")
    ligne += 1
    cellule(wsyn, f"A{ligne}", "Coût par famille TBM", police=F_GRAS)
    ligne += 1
    familles = sorted({p["famille"] for p in catalogue})
    FA = get_column_letter(col_tot + 3)
    for fam in familles:
        ecrire(f"  {fam}", lambda sc, _c, fam=fam: (
            f"=SUMIFS('Saisie {sc}'!{T}{premiere}:{T}{derniere},'Saisie {sc}'!{FA}{premiere}:{FA}{derniere},\"{fam}\")"))
    ligne += 1
    cellule(wsyn, f"A{ligne}", "Contrôles", police=F_GRAS)
    ligne += 1
    dec = get_column_letter(col_tot + 2)
    NP = get_column_letter(col_tot + 4)
    ecrire("Lignes avec quantité mais sans coût unitaire",
           lambda sc, _c: f"=SUMPRODUCT(('Saisie {sc}'!{NP}{premiere}:{NP}{derniere}>0)*NOT(ISNUMBER('Saisie {sc}'!G{premiere}:G{derniere})))",
           fmt="0")
    ecrire("Lignes avec quantité sur un poste non « Retenu »",
           lambda sc, _c: f"=SUMPRODUCT(('Saisie {sc}'!{NP}{premiere}:{NP}{derniere}>0)*('Saisie {sc}'!{dec}{premiere}:{dec}{derniere}<>\"Retenu\"))",
           fmt="0")
    cellule(wsyn, f"A{ligne}", "Postes du catalogue sans décision")
    cellule(wsyn, f"B{ligne}", f"=COUNTIFS(Postes!A2:A{der_p},\"<>S-*\",Postes!P2:P{der_p},\"\")", fmt="0")
    ligne += 1
    cellule(wsyn, f"A{ligne}", "Coûts unitaires sans valeur")
    cellule(wsyn, f"B{ligne}", f"=COUNTIFS('Coûts unitaires'!A2:A{der_c},\"<>\",'Coûts unitaires'!F2:F{der_c},\"\")", fmt="0")

    os.makedirs(os.path.dirname(os.path.abspath(args.sortie)), exist_ok=True)
    wb.save(args.sortie)
    print(f"Classeur écrit : {args.sortie} ({len(catalogue)} postes, coûts unitaires : {os.path.basename(chemin_cu)})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--opportunite", required=True)
    ap.add_argument("--archetypes", required=True, help="Liste séparée par des virgules : SaaS, IA, INT, ONP")
    ap.add_argument("--annees", type=int, default=3, help="Nombre d'années de run (1 à 10)")
    ap.add_argument("--sortie", required=True)
    ap.add_argument("--couts-unitaires", dest="couts_unitaires")
    construire(ap.parse_args())
