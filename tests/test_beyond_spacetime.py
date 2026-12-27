"""Regression tests for the Beyond Spacetime register and daily research allocation."""
import unittest

from scripts import validate_program as program


class BeyondSpacetime(unittest.TestCase):
    def setUp(self):
        self.plan = program.load('data/beyond-spacetime.json')
        self.ids = {r['id'] for r in program.load('data/experiments.json')['experiments']}

    def check(self, **changes):
        return program.verify_beyond_spacetime({**self.plan, **changes}, self.ids)

    def test_daily_plan(self):
        self.assertEqual(self.check(), {'tasks': 8, 'daily_planning_units': 10,
                                       'beyond_spacetime_units': 3, 'existing_programme_units': 7})

    def test_allocation_drift(self):
        for changes in [{'daily_share_percent': 20, 'existing_programme_share_percent': 80},
                        {'existing_programme_share_percent': 71}, {'daily_planning_units': 20},
                        {'daily_share_percent': 30.0}, {'owner_issue': 7}]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.check(**changes)

    def test_task_coverage_and_issue_mapping(self):
        tasks = self.plan['tasks']
        for variant in (tasks[:-1], tasks + [tasks[0]], tasks[:-1] + [tasks[0]],
                        [dict(t, issue=r['issue']) for t, r in zip(tasks, reversed(tasks))]):
            with self.assertRaises(ValueError):
                self.check(tasks=variant)

    def test_incomplete_or_invalid_tasks(self):
        bad = {key: ' ' for key in ('title', 'status', 'question', 'method', 'control',
                                     'rejection', 'lean_target', 'limits')}
        bad.update(id='BS-09', issue='29', priority='P9')
        tasks = self.plan['tasks']
        changes = [{key: value} for key, value in bad.items()]
        for field in ('related_experiments', 'sources'):
            changes.extend({field: value} for value in ([], [None], tasks[0][field] * 2))
        changes.extend([{'related_experiments': ['E101']}, {'sources': ['file:///invalid']}])
        for change in changes:
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.check(tasks=[dict(tasks[0], **change), *tasks[1:]])

    def test_progress_and_reordering_allowed(self):
        tasks = self.plan['tasks']
        tasks[0]['status'] = 'awaiting_review'
        self.assertEqual(self.check(tasks=list(reversed(tasks)))['tasks'], 8)
