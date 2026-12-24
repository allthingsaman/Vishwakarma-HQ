#!/usr/bin/env python3
"""Run before every commit:  python3 check.py

It checks that:
1. every project folder has its README.md, tasks/pending/ and tasks/done/;
2. every task folder is named NNN-short-name, holds task.md and spec.md, uses a number only once in its project,
   and is on its project's list (README.md) under the folder it is in now;
3. every link to a file inside this repo works;
4. no key, login, private file or e-mail address slipped in, and no forbidden word.

It prints what is wrong and exits with 1, or prints "All good" and exits with 0. Python 3.8+, nothing to install.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECTS = ['ClipKaro', 'PostKaro', 'EditKaro', 'DesignKaro', 'Gravity', 'Vidur', 'TulikaAI', 'shared']

# Words a project's folder must never hold (case ignored).
# EditKaro: a fresh window re-edits its test video as a fair test, so no task may name that video's subject.
FORBIDDEN = {'EditKaro': [r'doom']}

KEYS = [
    ('a Google key', r'AIza[0-9A-Za-z_\-]{35}'),
    ('an OpenAI or Anthropic key', r'\bsk-(?:ant-)?[A-Za-z0-9_\-]{20,}'),
    ('a GitHub token', r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{20,})'),
    ('a Groq key', r'\bgsk_[A-Za-z0-9]{20,}'),
    ('an NVIDIA key', r'\bnvapi-[A-Za-z0-9_\-]{20,}'),
    ('a Tavily key', r'\btvly-[A-Za-z0-9_\-]{16,}'),
    ('a Slack token', r'\bxox[abprs]-[A-Za-z0-9\-]{10,}'),
    ('a Telegram bot token', r'\b\d{8,10}:[A-Za-z0-9_\-]{35}\b'),
    ('a Meta token', r'\bEAA[A-Za-z0-9]{50,}'),
    ('an AWS key', r'\bAKIA[0-9A-Z]{16}\b'),
    ('a private key', r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    ('a password or secret', r'(?i)\b(?:api[_-]?key|secret|token|password)\b\s*[:=]\s*["\']?[A-Za-z0-9_\-/+]{16,}'),
]
EMAIL = re.compile(r'\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b')
EMAIL_OK = ('users.noreply.github.com', '@example.', 'git@github.com')
PRIVATE_NAMES = re.compile(r'(^|/)(\.env[^/]*|[^/]+\.env|[^/]+\.pem|[^/]+\.key|private/.*)$')
TASK_NAME = re.compile(r'^(\d{3})-[a-z0-9-]+$')
LINK = re.compile(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)|\b(?:href|src)="([^"]+)"')
FENCE = re.compile(r'^```.*?^```', re.S | re.M)
TEXT = {'.md', '.py', '.txt', '.json', '.yml', '.yaml', '.html', '.css', '.js', ''}


def files():
    """The files a commit would take: tracked, or new and not ignored."""
    try:
        out = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard'],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return [ROOT / f for f in out.splitlines() if (ROOT / f).is_file()]
    except (OSError, subprocess.CalledProcessError):
        return [f for f in ROOT.rglob('*') if f.is_file() and '.git' not in f.parts and 'private' not in f.parts]


def check_tasks(problems):
    for project in PROJECTS:
        base = ROOT / project
        readme = base / 'README.md'
        if not readme.is_file():
            problems.append(f'{project}: no README.md')
            continue
        listed = readme.read_text(encoding='utf-8')
        seen = {}
        for state in ('pending', 'done'):
            folder = base / 'tasks' / state
            if not folder.is_dir():
                problems.append(f'{project}: no tasks/{state}/ folder')
                continue
            for d in sorted(p for p in folder.iterdir() if p.is_dir()):
                where = f'{project}/tasks/{state}/{d.name}'
                m = TASK_NAME.match(d.name)
                if not m:
                    problems.append(f'{where}: name it NNN-short-name (small letters, digits and dashes)')
                    continue
                if m.group(1) in seen:
                    problems.append(f'{where}: number {m.group(1)} is also used by {seen[m.group(1)]}')
                seen[m.group(1)] = where
                for f in ('task.md', 'spec.md'):
                    if not (d / f).is_file():
                        problems.append(f'{where}: no {f}')
                if f'(tasks/{state}/{d.name}/task.md)' not in listed:
                    problems.append(f'{where}: not on the list in {project}/README.md (as tasks/{state}/{d.name}/task.md)')


def check_links(path, text, problems):
    for m in LINK.finditer(FENCE.sub('', text)):
        target = (m.group(1) or m.group(2)).split('#')[0].split('?')[0]
        if not target or re.match(r'^[a-z][a-z0-9+.\-]*:', target, re.I):
            continue                                   # a web link, mailto: or an anchor on the same page
        if not (path.parent / target).resolve().exists():
            problems.append(f'{path.relative_to(ROOT)}: broken link to {target}')


def check_contents(path, text, problems):
    rel = path.relative_to(ROOT).as_posix()
    for what, pattern in KEYS:
        if re.search(pattern, text):
            problems.append(f'{rel}: looks like {what}')
    for m in EMAIL.finditer(text):
        if not any(ok in m.group(0) or ok in text[max(0, m.start() - 4):m.end()] for ok in EMAIL_OK):
            problems.append(f'{rel}: an e-mail address ({m.group(0).split("@")[0][:2]}...@...)')
    project = rel.split('/')[0]
    for word in FORBIDDEN.get(project, []):
        if re.search(word, text, re.I):
            problems.append(f'{rel}: holds a forbidden word for {project} ({word})')


def main():
    problems = []
    check_tasks(problems)
    for path in files():
        rel = path.relative_to(ROOT).as_posix()
        if PRIVATE_NAMES.search(rel):
            problems.append(f'{rel}: a private file; move it out of this repo')
            continue
        if path.suffix.lower() not in TEXT:
            continue
        text = path.read_text(encoding='utf-8', errors='replace')
        if path.suffix.lower() in ('.md', '.html'):
            check_links(path, text, problems)
        if path.name != 'check.py':
            check_contents(path, text, problems)
    if problems:
        print(f'{len(problems)} problem(s):')
        for p in problems:
            print(' -', p)
        return 1
    print('All good')
    return 0


if __name__ == '__main__':
    sys.exit(main())
