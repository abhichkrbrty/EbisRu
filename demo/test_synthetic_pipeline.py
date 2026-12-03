"""Behavioral checks for original, entirely synthetic data."""
from copy import deepcopy
from pathlib import Path
import json
import unittest

from synthetic_pipeline import Session, example, normalize, pipeline, timestamp


class SyntheticPipelineTests(unittest.TestCase):
    def setUp(self):
        self.events, self.sessions, self.decisions = example()

    def test_expected_output_and_replay(self):
        expected = json.loads(Path(__file__).with_name('expected-output.json').read_text())
        self.assertEqual(pipeline(*example()), expected)
        self.assertEqual(pipeline(list(reversed(self.events)), self.sessions, self.decisions), expected)

    def test_future_suffix_does_not_change_earlier_features(self):
        original = pipeline(*example())['rows']
        mutated = deepcopy(self.events)
        for e in mutated:
            if e['id'] == 'q4':
                e.update(b=900, a=902)
        cutoff = self.sessions[0].start + 5
        earlier = lambda rows: [r for r in rows if timestamp(r['at']) < cutoff]
        self.assertEqual(earlier(original), earlier(pipeline(mutated, self.sessions, self.decisions)['rows']))

    def test_no_future_quote_or_cross_session_return(self):
        rows = pipeline(*example())['rows']
        for row in rows:
            if row['quote_at']:
                self.assertLessEqual(timestamp(row['quote_at']), timestamp(row['at']))
        b_rows = [r for r in rows if r['session'] == 'toy-session-B']
        self.assertEqual(b_rows[0]['reason'], 'no_quote')
        self.assertIsNone(b_rows[1]['past_log_return_bp'])

    def test_invalid_latest_quote_is_not_backfilled(self):
        row = pipeline(*example())['rows'][3]
        self.assertEqual(row['reason'], 'invalid_latest_quote')
        self.assertIsNone(row['midpoint'])
        self.assertIsNone(row['past_log_return_bp'])
        self.assertEqual(row['quote_at'], '2030-01-07T14:30:03Z')

    def test_stale_quote_and_broken_feature_history(self):
        rows = pipeline(*example())['rows']
        self.assertEqual(rows[5]['reason'], 'stale_quote')
        self.assertIsNone(rows[4]['past_log_return_bp'])
        self.assertIsNone(rows[5]['midpoint'])

    def test_hand_computed_past_return(self):
        self.assertEqual(pipeline(*example())['rows'][2]['past_log_return_bp'], 99.503309)

    def test_conflicting_duplicate_is_rejected(self):
        conflict = dict(self.events[0], b=98)
        with self.assertRaisesRegex(ValueError, 'Conflicting'):
            pipeline(self.events + [conflict], self.sessions, self.decisions)

    def test_outside_session_is_rejected(self):
        outside = dict(self.events[0], id='outside', at='2030-01-07T14:30:10Z')
        with self.assertRaisesRegex(ValueError, 'outside'):
            pipeline([outside], self.sessions, self.decisions)

    def test_nonfinite_numeric_and_bad_trade_are_rejected(self):
        for raw in [dict(self.events[0], b=float('nan')),
                    dict(self.events[0], a=float('inf')),
                    dict(self.events[1], n=0), dict(self.events[1], p=True)]:
            with self.assertRaises(ValueError):
                normalize(raw)

    def test_naive_timestamp_is_rejected(self):
        with self.assertRaises(ValueError):
            timestamp('2030-01-07T14:30:00')

    def test_overlapping_sessions_and_duplicate_decisions_are_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Overlapping'):
            pipeline(self.events, self.sessions + [Session('overlap', self.sessions[0].start + 1,
                                                         self.sessions[0].end)], self.decisions)
        with self.assertRaisesRegex(ValueError, 'Duplicate decision'):
            pipeline(self.events, self.sessions, self.decisions + self.decisions[:1])

    def test_same_timestamp_tie_is_deterministic(self):
        later_id = dict(self.events[0], id='q1-z', b=100, a=102)
        args = self.events + [later_id]
        a = pipeline(args, self.sessions, self.decisions)
        b = pipeline(list(reversed(args)), self.sessions, self.decisions)
        self.assertEqual(a, b)
        self.assertEqual(a['rows'][0]['midpoint'], 101)


if __name__ == '__main__':
    unittest.main()
