"""Exercise the shipped CK3 numeric triggers against dynasty snapshots, without launching a save."""
import operator
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPS = {'=': operator.eq, '<': operator.lt, '<=': operator.le, '>': operator.gt, '>=': operator.ge}


def parse(path):
    text = (ROOT / path).read_text('utf-8-sig')
    tokens = iter(re.findall(r'[^\s{}=<>]+|[<>]=?|[{}=]', re.sub(r'#.*', '', text)))

    def block():
        entries = []
        for key in tokens:
            if key == '}':
                break
            op, value = next(tokens), next(tokens)
            entries.append((key, op, block() if value == '{' else value))
        return entries
    return {key: value for key, _, value in block()}


TRIGGERS = parse('common/scripted_triggers/heike_outcomes.txt')
VALUES = parse('common/script_values/heike_values.txt')
CONSTANTS = {key: int(value) for key, value in VALUES.items() if isinstance(value, str)}
CONSTANTS.update(tier_duchy=3, tier_kingdom=4)


def matches(name, **snapshot):
    def number(key):
        if key.startswith('var:heike_'):
            return snapshot[key[10:]]
        return int(key) if key.isdecimal() else CONSTANTS[key]

    def evaluate(key, op, value):
        if key in ('AND', 'OR', 'NOT', 'NOR'):
            results = [evaluate(*entry) for entry in value]
            return {'AND': all(results), 'OR': any(results), 'NOT': not any(results), 'NOR': not any(results)}[key]
        if key in TRIGGERS:
            return all(evaluate(*item) for item in TRIGGERS[key]) == (value == 'yes')
        return OPS[op](number(key), number(value))
    return evaluate('heike_' + name, '=', 'yes')


class Chronicle(unittest.TestCase):
    def test_apex_requires_land_and_status(self):
        for land, rank, rulers, expected in [(19, 4, 1, False), (20, 4, 1, True), (14, 3, 4, False),
                                             (15, 3, 3, True), (100, 2, 20, False), (0, 6, 1, False)]:
            self.assertEqual(matches('at_apex', land=land, rank=rank, rulers=rulers), expected)

    def endings(self, expected, **changes):
        state = dict(chapter=2, peak_rank=4, rank=4, home=1, away=0, crown=1, land=20, remaining=100,
                     branches=1, concentration=100, major=0, fall_years=3, split_years=3,
                     fade_years=3, recovery_years=5, stable_years=0)
        state.update(changes)
        self.assertEqual([name for name in ('fall', 'scatter', 'fade', 'recover', 'endure')
                          if matches('can_' + name, **state)], expected)

    def test_fall_not_just_death_or_one_lost_war(self):
        self.endings([])
        self.endings([], chapter=0, stable_years=30)
        lost = dict(rank=2, chapter=3, home=0, away=3, crown=0, remaining=20, land=4, major=1)
        self.endings(['fall'], **lost)
        self.endings(['fall'], **lost, branches=2, concentration=50)
        self.endings([], **(lost | {'away': 1, 'chapter': 2}))
        self.endings([], **lost, fall_years=2)
        self.endings(['fall'], **(lost | {'rank': 0, 'land': 0, 'remaining': 0, 'branches': 0}))
        self.endings([], **(lost | {'rank': 4, 'remaining': 55}))

    def test_fragmentation_vs_retained_control(self):
        self.endings(['scatter'], branches=3, concentration=50, crown=0, major=1)
        self.endings([], branches=2, concentration=51, crown=0, major=1, recovery_years=4)
        self.endings([], branches=3, concentration=40, crown=1)
        self.endings(['fade'], rank=3, remaining=50, land=10, major=1)
        self.endings([], rank=3, remaining=51, major=1)
        self.endings([], rank=3, remaining=50, major=1, fade_years=2)

    def test_recovery_and_endurance(self):
        self.endings(['recover'], remaining=80, major=1, stable_years=30)
        self.endings([], remaining=79, major=1)
        self.endings([], rank=3, remaining=90, major=1)
        self.endings([], remaining=90, major=1, recovery_years=4)
        self.endings(['endure'], chapter=1, stable_years=30)
        self.endings([], chapter=1, stable_years=29)
        self.endings([], home=0, stable_years=30)
        self.endings([], crown=0, stable_years=30)


if __name__ == '__main__':
    unittest.main()
