#!/usr/bin/env python3
"""Reject Dutch prose and obsolete locale markers in the public working tree.

This offline regression check complements editorial review. The vocabulary
below is detector data. Source URLs, surnames and mathematical variables
alone do not count as prose.
"""
from pathlib import Path
import html
import json
import os
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'.git', '.lake', '.venv', '__pycache__', 'run-output', 'node_modules'}
WORD = re.compile(r"[^\W\d_]+", re.UNICODE)
URL = re.compile(r"https?://[^\s<>\]\)]+")
LOCALE = re.compile(r"""(?ix)
    \b(?:lang|language|locale)\b["']?\s*[:=]\s*["']?nl(?:[-_]nl)?\b
    |\b[a-z0-9_]+_nl\b(?!\.)
""")
# Single high-specificity tokens also cover short headings. Common words
# that occur in names or equations require a second, distinct marker.
DISTINCTIVE = frozenset("""
aannames aanname voornaamste samenvatting uitgewerkt goedgekeurd omschrijving bevinding bevindingen aangetoond afgeleid afleiding afleidingen afgerond afgelopen
afwijking afzonderlijke andere alsook aantal altijd antwoord antwoorden berekend
berekende berekening berekeningen bereik bevestigt beschrijving beschikbaar
besluit bewijs bewijzen blijft blokkeert bron bronnen bovengrens bijdrage
bijdragen conclusie controle controles daarvan deze dit daarom doordat duidelijk
eerder eerdere eigenwaarde eindstraal eerst eerstvolgende energievoorwaarden
expliciet fout fouten uitgevoerd gebruikt gegevens gedrag geldig geldt gedaan
geen gedeelde geval geeft gevoeligheid grenzen grootste hallo hieronder huidige
iedere ieder indien inhoud invoer juist kiezen kleinste klopt kracht ligt
materiaal maximale meting metingen methode modelonderzoek mogelijk natuurkunde
nederlands nederlandse nieuw nieuwe niet niets onderzoek onderzoeken onderzoekers
onze opgelost ontbreekt ontbreken ondergrens openbaar openbare openstaande
overzicht projectgroep publicatie publicaties rapportage rekenen
reistijd resultaat resultaten richting risico schil sluit stap stappen staat
studie studiesamenvatting taak testen tekst tijd titel toets toetsen
uitkomst uitkomsten uitvoering uitvoer uitleg validatie vastgelegd versie
vervolg verschil volgende voorlopig voorwaarde voorwaarden vraag vragen waar
waarom wanneer werkelijke werking werkt werkpakket wanddikte stabiel geschreven schrijf schrijven korte taal graag vandaag welkom wereld wiskunde wordt worden wijziging
zonder zwaartekracht zwaartekrachtsveld draait lichtsnelheid onderzoeksresultaten
lichaam handleiding doelstelling toekomst gebruikers instructies gecontroleerd
""".split())
COMMON = frozenset("""
aan alle alleen als bij buiten dat de door een en haar hebben het hier
hoe hun iets inwendig kan kun kunnen maar meer met moet naar nog ook onder
ons op over pas per steeds tegen tot tussen uit van veel volgens voor wat
weinig welke wel wij wil zal zich zij zijn zoals zou zodat
""".split())


def reason(text):
    text = unicodedata.normalize("NFKC", html.unescape(URL.sub(" ", text))).casefold()
    if LOCALE.search(text) or re.search(r'\]\([^)]*_nl\.', text):
        return "use English metadata"
    words = WORD.findall(text)
    hits = {w for w in words if w in DISTINCTIVE}
    if hits:
        return "Dutch vocabulary (" + ", ".join(sorted(hits)[:3]) + ")"
    # Allow e.g. de Sitter and van der Waals, ISO codes, SI symbols and
    # English phrases such as 'met the threshold'. Look for clusters.
    indexes = [(i, w) for i, w in enumerate(words) if w in COMMON]
    for (i, a), (j, b) in zip(indexes, indexes[1:]):
        if j - i <= 5 and a != b and {a, b} - {'de', 'van', 'en', 'over', 'per', 'met'}:
            return "check language (" + a + ", " + b + ")"
    return None


def fields(text, ext):
    if ext == '.json':
        try:
            obj = json.loads(text)
        except ValueError:
            pass  # The format validator reports invalid JSON. Still scan the text.
        else:
            def strings(value):
                if isinstance(value, dict):
                    for key, entry in value.items():
                        yield key, key
                        yield from strings(entry)
                elif isinstance(value, list):
                    for entry in value:
                        yield from strings(entry)
                elif isinstance(value, str):
                    for line in value.splitlines():
                        yield 'value', line
            if LOCALE.search(URL.sub(" ", text)):
                yield 'metadata', text
            yield from strings(obj)
            return
    yield from enumerate(text.splitlines(), 1)


def violations(root=ROOT):
    root = Path(root)
    for folder, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for name in sorted(names):
            path = Path(folder) / name
            rel = path.relative_to(root)
            if name.startswith('.env') or name.endswith(('.pyc', '.pyo')):
                continue
            if path.is_symlink() or not path.is_file():
                yield f'{rel}: expected a regular file'
                continue
            if any(re.search(r'(?i)(?:^|[_.,-])nl(?:[_.-]|$)', part)
                   or DISTINCTIVE.intersection(WORD.findall(part.casefold())) for part in rel.parts):
                yield f'{rel}: use an English filename'
            if path == Path(__file__).resolve():
                continue  # The vocabulary itself, never a project content directory.
            try:
                raw = path.read_text(encoding='utf-8-sig')
            except UnicodeDecodeError:
                if path.suffix.lower() not in {'.npz', '.png', '.jpg', '.jpeg', '.gif', '.pdf', '.webp', '.woff2'}:
                    yield f'{rel}: expected UTF-8 text or a reviewed binary format'
                continue
            for where, line in fields(raw, path.suffix.lower()):
                issue = reason(line)
                if issue:
                    yield f'{rel}:{where}: {issue}'
                    break


if __name__ == '__main__':
    errors = list(violations())
    print(json.dumps({'status': 'FAIL' if errors else 'PASS', 'language': 'en', 'problems': errors}, indent=2))
    sys.exit(bool(errors))
