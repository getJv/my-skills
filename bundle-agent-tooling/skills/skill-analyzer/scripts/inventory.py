#!/usr/bin/env python3
"""Bounded, read-only static inventory; never execute candidate content."""

import argparse
import json
import os
import re
import stat
import sys
import unicodedata
from pathlib import Path

VCS = {'.git', '.hg', '.svn'}
SCRIPTS = {'.py', '.sh', '.bash', '.zsh', '.js', '.mjs', '.cjs', '.ts', '.rb', '.pl', '.ps1', '.bat', '.cmd', '.php', '.lua'}
MANIFESTS = {'package.json', 'pyproject.toml', 'setup.py', 'setup.cfg', 'requirements.txt', 'Pipfile', 'Cargo.toml', 'go.mod', 'Gemfile', 'composer.json', 'plugin.json', 'marketplace.json'}
LOCKS = {'package-lock.json', 'npm-shrinkwrap.json', 'yarn.lock', 'pnpm-lock.yaml', 'poetry.lock', 'Pipfile.lock', 'uv.lock', 'Cargo.lock', 'go.sum', 'Gemfile.lock', 'composer.lock'}
URL = re.compile(r'https?://[^\s<>"\']+', re.I)
LOCAL = re.compile(r'(?<![\w/])(?:\.{1,2}/[\w.\-/]+|\]\((?!https?://|#|mailto:)[^\s)]+)', re.I)


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError('must be positive')
    return number


def inventory(root, args):
    summary = dict(directories=0, files=0, symlinks=0, special=0, bytes=0, lines=0, inspected_bytes=0)
    result = dict(schema_version=1, candidate='.', inventory_complete=True, summary=summary,
                  files=[], observations=dict(skills=[], excluded_vcs_directories=0), limitations=[])
    limits = result['limitations']
    entries_seen = 0
    stopped = False

    def limit(path, reason):
        limits.append(dict(path=path, reason=reason))

    def visit(directory, depth):
        nonlocal entries_seen, stopped
        try:
            with os.scandir(directory) as scan:
                entries = []
                for entry in scan:
                    if len(entries) >= args.max_entries - entries_seen:
                        limit(directory.relative_to(root).as_posix(), 'directory entry limit reached; directory skipped')
                        return
                    entries.append(entry)
                entries.sort(key=lambda e: e.name)
        except OSError:
            limit(directory.relative_to(root).as_posix(), 'directory inaccessible')
            return
        for entry in entries:
            if stopped:
                return
            if entries_seen >= args.max_entries:
                limit('.', 'entry limit reached')
                stopped = True
                return
            entries_seen += 1
            path = Path(entry.path)
            rel = path.relative_to(root).as_posix()
            try:
                info = entry.stat(follow_symlinks=False)
            except OSError:
                limit(rel, 'metadata inaccessible')
                continue
            mode = info.st_mode
            if stat.S_ISLNK(mode):
                summary['symlinks'] += 1
                result['files'].append(dict(path=rel, type='symlink'))
                continue
            if stat.S_ISDIR(mode):
                if entry.name in VCS:
                    result['observations']['excluded_vcs_directories'] += 1
                    continue
                summary['directories'] += 1
                result['files'].append(dict(path=rel, type='directory'))
                if depth >= args.max_depth:
                    limit(rel, 'depth limit reached')
                else:
                    visit(path, depth + 1)
                continue
            if not stat.S_ISREG(mode):
                summary['special'] += 1
                result['files'].append(dict(path=rel, type='special'))
                limit(rel, 'special file skipped')
                continue
            summary['files'] += 1
            summary['bytes'] += info.st_size
            record = dict(path=rel, type='file', bytes=info.st_size, lines=None,
                          executable=bool(mode & 0o111), shebang=None,
                          script_extension=path.suffix.lower() in SCRIPTS,
                          manifest=entry.name in MANIFESTS, lockfile=entry.name in LOCKS,
                          binary=None, url_indicators=None, local_reference_indicators=None,
                          unicode_controls=None, inspected_bytes=0)
            result['files'].append(record)
            if entry.name == 'SKILL.md':
                result['observations']['skills'].append(rel)
            remaining = max(0, args.max_total_bytes - summary['inspected_bytes'])
            allowed = min(info.st_size, args.max_file_bytes, remaining)
            if allowed < info.st_size:
                limit(rel, 'file or total byte limit reached')
            if allowed == 0 and info.st_size:
                continue
            try:
                flags = os.O_RDONLY | getattr(os, 'O_BINARY', 0) | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0)
                fd = os.open(path, flags)
                try:
                    actual = os.fstat(fd)
                    if not stat.S_ISREG(actual.st_mode) or (actual.st_dev, actual.st_ino) != (info.st_dev, info.st_ino):
                        raise OSError('file changed')
                    with os.fdopen(fd, 'rb') as stream:
                        fd = -1
                        data = stream.read(allowed)
                finally:
                    if fd != -1:
                        os.close(fd)
            except OSError:
                limit(rel, 'file inaccessible or changed during inspection')
                continue
            if len(data) < allowed:
                limit(rel, 'file changed or short read')
            record['inspected_bytes'] = len(data)
            summary['inspected_bytes'] += len(data)
            record['shebang'] = data.startswith(b'#!')
            record['binary'] = b'\x00' in data
            if record['binary']:
                continue
            try:
                content = data.decode('utf-8')
            except UnicodeDecodeError:
                limit(rel, 'invalid or truncated UTF-8')
                continue
            lines = content.count('\n') + (1 if content and not content.endswith('\n') else 0)
            record['lines'] = lines
            summary['lines'] += lines
            record['url_indicators'] = len(URL.findall(content))
            record['local_reference_indicators'] = len(LOCAL.findall(content))
            record['unicode_controls'] = sum(1 for c in content if unicodedata.category(c) in ('Cf', 'Cc') and c not in '\n\r\t')

    visit(root, 1)
    result['files'].sort(key=lambda item: item['path'])
    result['observations']['skills'].sort()
    limits.sort(key=lambda item: (item['path'], item['reason']))
    result['inventory_complete'] = not limits
    return result


class InputParser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f'{self.prog}: error: {message}\n')


def main(argv=None):
    parser = InputParser(description=__doc__)
    parser.add_argument('candidate_directory')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--max-entries', type=positive, default=20000)
    parser.add_argument('--max-depth', type=positive, default=32)
    parser.add_argument('--max-file-bytes', type=positive, default=1048576)
    parser.add_argument('--max-total-bytes', type=positive, default=33554432)
    args = parser.parse_args(argv)
    root = Path(args.candidate_directory)
    if root.is_symlink() or not root.is_dir():
        print('error: candidate must be an accessible non-symlink directory', file=sys.stderr)
        return 1
    try:
        result = inventory(root, args)
    except OSError:
        print('error: inventory failed', file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=True, indent=2))
    else:
        print('Static inventory (paths relative to candidate directory)')
        print('Complete:', result['inventory_complete'])
        print('Summary:', ', '.join(f'{k}={v}' for k, v in result['summary'].items()))
        for item in result['files']:
            print(json.dumps(item, ensure_ascii=True, sort_keys=True))
        for item in result['limitations']:
            safe_path = item['path'].encode('unicode_escape').decode('ascii')
            print(f"Limitation: {safe_path}: {item['reason']}")
    return 0 if result['inventory_complete'] else 2


if __name__ == '__main__':
    sys.exit(main())
