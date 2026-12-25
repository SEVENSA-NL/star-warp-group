"""Check the Lean register. With --build, also compile every proof file.

Without --build this needs no Lean and proves nothing: it only checks that the register covers
every finding and that each named theorem exists, is printed and uses no shortcut.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {'validated', 'partial', 'not_validated'}
AXIOMS = {'propext', 'Classical.choice', 'Quot.sound'}
SHORTCUTS = re.compile(r'\b(sorry|admit|axiom|native_decide|ofReduceBool|unsafe|implemented_by|extern|opaque'
                       r'|skipKernelTC|add_decl_doc|elab|macro|syntax)\b')
PRINTED = re.compile(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)")


def strip_comments(text):
    """Remove Lean comments, including nested blocks."""
    out, depth, i = [], 0, 0
    while i < len(text):
        two = text[i:i+2]
        if two == '/-':
            depth, i = depth+1, i+2
        elif two == '-/' and depth:
            depth, i = depth-1, i+2
        elif two == '--' and not depth:
            i = text.find('\n', i)
            if i < 0:
                break
        else:
            if not depth:
                out.append(text[i])
            i += 1
    return ''.join(out)


def theorems(text):
    """Full names of public theorems, and of those with a printed axiom list."""
    space, public, printed = [], set(), set()
    for line in strip_comments(text).splitlines():
        if m := re.match(r'namespace (\S+)', line):
            space.append(m[1])
        elif re.match(r'end \S+', line) and space:
            space.pop()
        elif m := re.match(r'(?:@\[.*?\] )?(?:theorem|lemma) (\S+)', line):
            public.add('.'.join(space+[m[1]]))
        elif m := re.match(r'#print axioms (\S+)', line):
            printed.add('.'.join(space+[m[1]]))
    return public, printed


def check(root=ROOT):
    """Return problems and the set of public theorem names."""
    formal, problems, known = root/'formal', [], set()
    lake = (formal/'lakefile.toml').read_text()
    files = sorted(formal.glob('*.lean'))
    for path in files:
        text = path.read_text(encoding='utf-8')
        if m := SHORTCUTS.search(strip_comments(text)):
            problems.append(f'{path.name}: {m[1]} is not allowed')
        targets = re.search(r'defaultTargets = \[(.*?)\]', lake)[1]
        if f'"{path.stem}"' not in targets or f'name = "{path.stem}"' not in lake:
            problems.append(f'{path.name}: not a default build target')
        public, printed = theorems(text)
        problems += [f'{path.name}: axioms of {n} are not printed' for n in sorted(public-printed)]
        known |= public
    register = json.loads((formal/'validation.json').read_text(encoding='utf-8'))
    if set(register['allowed_axioms']) != AXIOMS or set(register['statuses']) != STATUSES:
        problems.append('validation.json: unknown axioms or statuses')
    present = {p.stem for p in (root/'findings').glob('SWG-F-*.json')}
    problems += [f'{f}: missing in the register' for f in sorted(present-set(register['findings']))]
    problems += [f'{f}: no such finding' for f in sorted(set(register['findings'])-present)]
    for name, item in register['findings'].items():
        if item['status'] not in STATUSES:
            problems.append(f'{name}: unknown status')
        problems += [f'{name}: no public theorem {t}' for t in item.get('theorems', [])
                     if 'StarWarp.'+t not in known]
        if item['status'] != 'not_validated' and not (
                item.get('claim') and item.get('theorems') and item.get('model_inputs')):
            problems.append(f'{name}: claim, theorems and model inputs are required')
        if item['status'] == 'partial' and not item.get('not_proved'):
            problems.append(f'{name}: a partial status must name what is not proved')
    return problems, known


def judge(code, text, known):
    """Problems in one compiler run: exit code and output."""
    problems, seen = [f'lake build exited with {code}', text[-3000:]] if code else [], set()
    for theorem, used in PRINTED.findall(text):
        seen.add(theorem)
        extra = {a.strip() for a in used.split(',') if a.strip()}-AXIOMS
        if extra:
            problems.append(f'{theorem}: extra axioms {sorted(extra)}')
    return problems+[f'{t}: axioms were not reported' for t in sorted(known-seen)]


def build(known, root=ROOT):
    """Compile all default targets with warnings fatal. Lake replays output of unchanged files."""
    run = subprocess.run(['lake', 'build', '--wfail'], cwd=root/'formal', capture_output=True, text=True)
    return judge(run.returncode, run.stdout+run.stderr, known)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--build', action='store_true', help='compile all proofs with the pinned Lean')
    options = parser.parse_args()
    problems, known = check()
    if options.build and not problems:
        problems = build(known)
    print(json.dumps(dict(status='FAIL' if problems else 'PASS', theorems=len(known),
                          compiled=options.build and not problems, problems=problems), indent=2))
    return bool(problems)


if __name__ == '__main__':
    sys.exit(main())
