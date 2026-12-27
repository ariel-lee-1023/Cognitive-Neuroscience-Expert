#!/usr/bin/env python3
"""Check archived and current answer evidence against their respective inputs.

By default verify all three runs. The current check always uses the complete live
runtime. Neither mode assigns grades or tests a new model.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_COMMIT = '4e22155391bf0c5ca3a1106d0bb557322b4e4654'
ARCHIVE_RESULTS = 'sha256:77f8165a8d8846e08842c9b32af591d2cfe8856de04d5f2158dec35ac5643db0'
FIRST_RESULTS = 'sha256:597b85fe68cf23b484127a382306d39c911180a2358345c4b9ed3053b255e43e'
FIRST_REVISION = 'sha256:355196db40bb73005921095a0ecaa7bfdf1705b5b8e79f06a4c35fb58fa7b04f'
CORRECTION = 'sha256:40cb6e9bcd02b081b02942d09e092da874445491c6f2c2a371672edcfcb4be41'
REVISED_RUNTIME = 'sha256:d0a4a74a71db0330308b0ef1c1a37c1d0fc108c8e370c6f89cb1bcd8affed4c1'
SUITES = [('acceptance-suite.json', 'suite_hash'),
          ('acceptance-regressions.json', 'regression_suite_hash')]


def digest(data):
    return 'sha256:' + hashlib.sha256(data).hexdigest()


def sha(path):
    return digest(path.read_bytes())


def load(path):
    def unique(pairs):
        out = {}
        for key, value in pairs:
            if key in out:
                raise ValueError(f'duplicate key {key!r} in {path.name}')
            out[key] = value
        return out
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)


def combined(files):
    return digest(json.dumps(files, sort_keys=True).encode())


def runtime_files(root):
    paths = [root/'SKILL.md', *sorted((root/'references').rglob('*.md'))]
    for path in paths:
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError(f'invalid runtime path {path.name}')
    return {p.relative_to(root).as_posix(): sha(p) for p in paths}


def runtime_hash(root=ROOT):
    return combined(runtime_files(root))


def archive(root):
    """The 2026-09-12 result pins a hash of the entire historical file map."""
    data = load(root/'fidelity-ledger'/'acceptance-archive.json')
    files = data['files']
    if data['commit'] != ARCHIVE_COMMIT or data['hash'] != combined(files):
        raise ValueError('archive file map or commit changed')
    summary = 'pinned manifest only (no local object)'
    if not (root/'.git').exists() or not shutil.which('git'):
        return files, summary
    args = ['git', '--no-replace-objects', '-C', str(root)]
    if subprocess.run(args + ['cat-file', '-e', ARCHIVE_COMMIT + '^{commit}'],
                      stderr=subprocess.DEVNULL).returncode:
        return files, summary
    paths = subprocess.check_output(
        args + ['ls-tree', '-r', '--name-only', '-z', ARCHIVE_COMMIT,
                'SKILL.md', 'references/']).decode().split('\0')
    actual = {p: digest(subprocess.check_output(
        args + ['cat-file', 'blob', f'{ARCHIVE_COMMIT}:{p}']))
        for p in paths if p.endswith('.md') and p.count('/') <= 1}
    if files != actual:
        raise ValueError('archive differs from original Git blobs')
    return files, 'pinned manifest and original Git blobs'


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def assess(case, run, errors):
    key = case['id']
    assessments = run.get('assessments', {})
    if not assessments or set(assessments) != set(case['criteria']):
        errors.append(f'{key}: incomplete rubric')
    for item, entry in assessments.items():
        if entry.get('status') not in ('pass', 'limited', 'fail') or not nonempty(entry.get('rationale')):
            errors.append(f'{key}/{item}: missing status or rationale')
    if not nonempty(run.get('usefulness_review')):
        errors.append(f'{key}: missing usefulness review')
    if run.get('accepted') is not all(e.get('status') == 'pass' for e in assessments.values()):
        errors.append(f'{key}: acceptance inconsistent with grades')


def first_inputs(root, directory):
    """Validate the earlier file map. Recover exact earlier inputs when possible."""
    if sha(directory/'revision.json') != FIRST_REVISION or sha(directory/'correction.json') != CORRECTION:
        raise ValueError('development revision or correction changed')
    files = load(directory/'runtime.json')
    if runtime_hash(root) != REVISED_RUNTIME:
        return files, 'pinned development manifest only (runtime has moved)'
    rebuilt = runtime_files(root)
    for edit in load(directory/'revision.json')['passages']:
        name = edit['path']
        if name not in rebuilt:
            raise ValueError('unexpected revision path')
        data = (root/name).read_bytes()
        after, before = edit['revised'].encode(), edit['earlier'].encode()
        if data.count(after) != 1:
            raise ValueError('ambiguous development revision')
        rebuilt[name] = digest(data.replace(after, before, 1))
    if rebuilt != files:
        raise ValueError('development file map does not match reconstructed inputs')
    return files, 'pinned manifest and reconstructed inputs'


def check_run(root, files, run, case, historical, errors, development=False):
    key = case['id']
    base = root/'fidelity-ledger'
    runs = base/'acceptance-runs' if historical else base/'acceptance-current'/'runs'
    if development:
        runs = base/'acceptance-development'/'runs'
    directory = runs/key
    if (run.get('artifact_directory') != directory.relative_to(root).as_posix()
            or directory.resolve() != root.resolve()/directory.relative_to(root)):
        errors.append(f'{key}: invalid artifact directory')
        return
    for name, field in [('answer.md', 'answer_hash'), ('run.json', 'execution_record_hash'),
                        ('input-manifest.json', 'input_manifest_hash')]:
        path = directory/name
        if (not path.is_file() or path.is_symlink() or sha(path) != run.get(field)
                or not path.read_bytes().strip()):
            errors.append(f'{key}: stale/missing {name}')
            return
    manifest = load(directory/'input-manifest.json')
    record = load(directory/'run.json')
    if manifest.get('prompt') != case['prompt']:
        errors.append(f'{key}: prompt mismatch')

    available = manifest['available_references']
    exposed = {'SKILL.md', *('references/' + f for f in available)}
    if len(exposed) != len(available) + 1 or not exposed <= set(files):
        errors.append(f'{key}: invalid fixture')
    sources = manifest['source_hashes']
    if 'SKILL.md' not in sources or not set(sources) <= exposed:
        errors.append(f'{key}: invalid source inventory')
    for relative, expected in sources.items():
        if relative not in files or files[relative] != expected:
            errors.append(f'{key}: stale source {relative}')
    if not historical:
        previous = load(base/'acceptance-runs'/key/'input-manifest.json')
        expected = (set(files) if key == 'mechanism-fit' else
                    {'SKILL.md', *('references/' + f for f in previous['available_references'])})
        if exposed != expected or set(sources) != expected:
            errors.append(f'{key}: fixture coverage changed')
        read = set(record['source_files_read'])
        if not {'SKILL.md', 'task.txt'} <= read or not read <= exposed | {'task.txt'}:
            errors.append(f'{key}: invalid read record')
        if case.get('references_required') and not read.intersection(exposed - {'SKILL.md'}):
            errors.append(f'{key}: no required reference read')
        if (not nonempty(record.get('read_scope')) or manifest['task_hash'] !=
                digest((case['prompt'] + '\n').encode())):
            errors.append(f'{key}: incomplete execution detail')
    assess(case, run, errors)


def verify(root, historical, development=False):
    ledger = root/'fidelity-ledger'
    results = ledger/'acceptance-results.json' if historical else ledger/'acceptance-current'/'results.json'
    errors = []
    if development:
        if historical:
            raise ValueError('ambiguous run')
        directory = ledger/'acceptance-development'
        results = directory/'results.json'
        files, note = first_inputs(root, directory)
        if sha(results) != FIRST_RESULTS:
            errors.append('development results changed')
    elif historical:
        files, note = archive(root)
        if sha(results) != ARCHIVE_RESULTS:
            errors.append('archived results changed')
    else:
        files, note = runtime_files(root), 'live runtime'
    result = load(results)
    if result.get('status') != 'completed':
        errors.append('execution incomplete')
    tasks = []
    for name, field in SUITES:
        if sha(ledger/name) != result.get(field):
            errors.append(f'stale {name}')
        tasks.extend(load(ledger/name)['tasks'])
    expected = {t['id']: t for t in tasks}
    if len(expected) != len(tasks) or len(expected) != 12:
        errors.append('unexpected case set')
    if result.get('runtime_content_hash') != combined(files):
        errors.append('stale runtime content')
    if not nonempty(result.get('model')) or not result.get('settings'):
        errors.append('model or settings missing')
    runs = result['runs']['core_references']
    ids = [r['id'] for r in runs]
    if set(result['runs']) != {'core_references'} or len(ids) != len(set(ids)) or set(ids) != set(expected):
        errors.append('missing, extra or duplicate runs')
    contexts = [r.get('fresh_context_id') for r in runs]
    if not all(map(nonempty, contexts)) or len(contexts) != len(set(contexts)):
        errors.append('invalid or reused contexts')

    if not historical:
        previous = load(ledger/'acceptance-results.json')['runs']['core_references']
        if set(contexts).intersection(r['fresh_context_id'] for r in previous):
            errors.append('archived contexts reused')
        current = ledger/('acceptance-development' if development else 'acceptance-current')
        if not development:
            earlier = load(ledger/'acceptance-development'/'results.json')['runs']['core_references']
            if set(contexts).intersection(r['fresh_context_id'] for r in earlier):
                errors.append('development contexts reused')
        if {path.name for path in (current/'runs').iterdir() if path.is_dir()} != set(expected):
            errors.append('unexpected run directories')
        if result.get('purpose') != 'regression' or not nonempty(result.get('reviewer')):
            errors.append('missing regression or reviewer declaration')
    for run in runs:
        case = expected.get(run['id'])
        if case and Path(case['id']).name == case['id'] and case['id'] not in ('.', '..'):
            check_run(root, files, run, case, historical, errors, development)
        else:
            errors.append('invalid case ID')
    return errors, len(runs), note


def run_check(root, historical, development=False):
    try:
        return verify(Path(root), historical, development)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError) as exc:
        return [f'invalid evidence ({exc})'], 0, 'verification incomplete'


def check(root=ROOT):
    """Keep the original return shape and current-case count for callers."""
    old, _, _ = run_check(root, True)
    current, count, _ = run_check(root, False)
    first, _, _ = run_check(root, False, True)
    return old + first + current, count


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument('--historical', action='store_true', help='only the September archive')
    scope.add_argument('--current', action='store_true', help='only the current regression')
    scope.add_argument('--development', action='store_true', help='only the first December run')
    args = parser.parse_args()
    failures = []
    for option, label in [('historical', 'Archive'), ('development', 'Development'), ('current', 'Current')]:
        if any(vars(args).values()) and not getattr(args, option):
            continue
        issues, count, source = run_check(ROOT, option == 'historical', option == 'development')
        print(f'{label} ({source}) — {count} cases, {len(issues)} record errors')
        for issue in issues:
            print(issue)
        failures.extend(issues)
    raise SystemExit(bool(failures))
