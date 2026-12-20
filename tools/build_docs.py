#!/usr/bin/env python3
"""Rebuild the GitHub Pages folder docs/ from the skill.

  python3 tools/build_docs.py

Writes:
  docs/index.html                the player: plays a lecture that any AI wrote
  docs/examples/*.json           the example lectures (open them with ?lecture=examples/NAME.json)
  docs/professor-tafel-skill.zip the skill for chat apps (Gemini app, ChatGPT): SKILL.md at the top,
                                 without the HTML template, so the AI writes the lecture as JSON
                                 for the player
"""
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / 'plugins' / 'professor-tafel' / 'skills' / 'professor-tafel'
BUILD = SKILL / 'scripts' / 'build.py'
DOCS = ROOT / 'docs'

# files of the skill that go into the chat-app ZIP (all of them are types the apps accept)
APP_FILES = [
    'SKILL.md',
    'references/lecture-format.md',
    'scripts/build.py',
    'assets/ui-en.json',
    'assets/any-ai-prompt.md',
    'examples/kombinatorik.json',
    'examples/pythagoras-en.json',
]


def run(*args):
    r = subprocess.run([sys.executable, str(BUILD), *args], capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    sys.stderr.write(r.stderr)
    if r.returncode:
        sys.exit(f'build.py {" ".join(args)} failed')


def main():
    DOCS.mkdir(exist_ok=True)
    (DOCS / '.nojekyll').touch()
    run('--player', str(DOCS / 'index.html'))

    ex_dir = DOCS / 'examples'
    if ex_dir.exists():
        shutil.rmtree(ex_dir)
    ex_dir.mkdir()
    for src in sorted((SKILL / 'examples').glob('*.json')):
        run('--check', str(src))
        shutil.copyfile(src, ex_dir / src.name)
        print(f'copied: docs/examples/{src.name}')

    zpath = DOCS / 'professor-tafel-skill.zip'
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for rel in APP_FILES:
            info = zipfile.ZipInfo(rel, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, (SKILL / rel).read_bytes())
    print(f'built: {zpath.relative_to(ROOT)} ({zpath.stat().st_size // 1024} KB, {len(APP_FILES)} files)')


if __name__ == '__main__':
    main()
