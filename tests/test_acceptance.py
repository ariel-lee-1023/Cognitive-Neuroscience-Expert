"""Regression tests for the versioned answer checker, with deliberate corruption."""
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = spec_from_file_location('record_checker', ROOT/'fidelity-ledger'/'check_acceptance.py')
checker = module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


class RecordTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.book = self.root/'fidelity-ledger'
        self.book.mkdir()
        shutil.copyfile(ROOT/'SKILL.md', self.root/'SKILL.md')
        shutil.copytree(ROOT/'references', self.root/'references')
        for path in (ROOT/'fidelity-ledger').glob('acceptance-*'):
            target = self.book/path.name
            if path.is_file():
                shutil.copyfile(path, target)
            else:
                shutil.copytree(path, target)

    def test_all_three_without_git(self):
        self.assertEqual(checker.check(self.root), ([], 12))
        self.assertIn('manifest only', checker.run_check(self.root, True)[2])
        self.assertIn('reconstructed', checker.run_check(self.root, False, True)[2])

    def test_archive_does_not_require_the_new_library(self):
        (self.root/'SKILL.md').write_text('updated\n')
        self.assertEqual(checker.run_check(self.root, True)[0], [])
        self.assertEqual(checker.run_check(self.root, False, True)[0], [])
        self.assertIn('stale runtime content', checker.run_check(self.root, False)[0])

    def test_one_more_unread_source_is_a_new_runtime(self):
        (self.root/'references'/'unexpected.md').write_text('later\n')
        self.assertIn('stale runtime content', checker.check(self.root)[0])

    def test_historical_file_map_is_pinned(self):
        path = self.book/'acceptance-archive.json'
        data = json.loads(path.read_text())
        data['files']['SKILL.md'] = checker.sha(self.root/'SKILL.md')
        data['hash'] = checker.combined(data['files'])
        path.write_text(json.dumps(data))
        self.assertIn('stale runtime content', checker.run_check(self.root, True)[0])

    def test_changed_answer_in_each_generation(self):
        for directory, options in [('acceptance-runs', (True,)),
                                   ('acceptance-development/runs', (False, True)),
                                   ('acceptance-current/runs', (False,))]:
            with self.subTest(directory=directory):
                answer = self.book/directory/'information-count'/'answer.md'
                answer.write_text('changed\n')
                self.assertTrue(any('stale/missing answer' in e for e in
                                    checker.run_check(self.root, *options)[0]))

    def test_first_revision_is_pinned(self):
        (self.book/'acceptance-development'/'revision.json').write_text('{}')
        self.assertTrue(checker.run_check(self.root, False, True)[0])

    def test_shared_criteria_are_pinned(self):
        file = self.book/'acceptance-suite.json'
        file.write_bytes(file.read_bytes() + b'\n')
        for opts in [(True,), (False, True), (False,)]:
            self.assertIn('stale acceptance-suite.json', checker.run_check(self.root, *opts)[0])

    def test_duplicate_context_and_inconsistent_grade(self):
        path = self.book/'acceptance-current'/'results.json'
        data = checker.load(path)
        first, second = data['runs']['core_references'][:2]
        second['fresh_context_id'] = first['fresh_context_id']
        second['accepted'] = not second['accepted']
        path.write_text(json.dumps(data))
        issues = checker.run_check(self.root, False)[0]
        self.assertIn('invalid or reused contexts', issues)
        self.assertTrue(any('inconsistent with grades' in e for e in issues))

    def test_multiple_equal_keys_rejected(self):
        (self.book/'acceptance-results.json').write_text('{"runs": [], "runs": {}}')
        self.assertIn('duplicate key', checker.run_check(self.root, True)[0][0])

    def test_missing_case_rejected(self):
        path = self.book/'acceptance-current'/'results.json'
        data = checker.load(path)
        data['runs']['core_references'].pop()
        path.write_text(json.dumps(data))
        self.assertIn('missing, extra or duplicate runs', checker.run_check(self.root, False)[0])


if __name__ == '__main__':
    unittest.main()
