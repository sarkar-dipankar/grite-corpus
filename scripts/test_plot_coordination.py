import unittest

from plot_coordination import aggregate


class CoordinationIntervalTests(unittest.TestCase):
    def test_interval_uses_sample_deviation_across_seeds(self):
        rows = [
            dict(arm="no-coord", n_agents=2, duplicate_work_rate=rate,
                 conflicting_edits=0, goodput=1, lock_denials=0)
            for rate in (0, 1)
        ]
        mean, interval = aggregate(rows)["no-coord"][2]["dup"]
        self.assertEqual(mean, 0.5)
        self.assertAlmostEqual(interval, 0.98)
        self.assertEqual(aggregate(rows[:1])["no-coord"][2]["dup"], (0, 0))
