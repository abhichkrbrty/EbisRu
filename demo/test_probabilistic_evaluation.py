"""Behavioral checks for the independent synthetic evaluation example."""

import unittest

from probabilistic_evaluation import Forecast, Outcome, brier, empirical_crps, evaluate


class ProbabilisticEvaluationTests(unittest.TestCase):
    def test_point_mass_crps_is_absolute_error(self):
        self.assertEqual(empirical_crps((2.0,), 5.0), 3.0)

    def test_crps_includes_pairwise_dispersion(self):
        self.assertEqual(empirical_crps((0.0, 2.0), 1.0), 0.5)

    def test_brier_is_proper_squared_probability_error(self):
        self.assertEqual(brier(0.25, 1), 0.5625)
        self.assertEqual(brier(0.0, 0), 0.0)

    def test_unsupported_outcomes_do_not_become_zero_labels(self):
        result = evaluate([Forecast("a", 0, 1, 0, (0.0,))], [Outcome("a", 1, 1, None)], 1)
        self.assertEqual(result["supported_forecasts"], 0)
        self.assertEqual(result["unsupported_forecasts"], 1)
        self.assertIsNone(result["date_weighted_crps"])

    def test_late_published_forecast_is_rejected(self):
        with self.assertRaises(ValueError):
            Forecast("a", 2, 1, 3, (0.0,))

    def test_endpoint_is_not_silently_extended(self):
        result = evaluate([Forecast("a", 0, 1, 0, (0.0,))], [Outcome("a", 2, 2, 1.0)], 2)
        self.assertEqual(result["supported_forecasts"], 0)

    def test_outcome_availability_is_respected(self):
        result = evaluate([Forecast("a", 0, 1, 0, (0.0,))], [Outcome("a", 1, 3, 1.0)], 2)
        self.assertEqual(result["unsupported_forecasts"], 1)

    def test_future_suffix_mutation_does_not_change_earlier_score(self):
        forecasts = [Forecast("a", 0, 1, 0, (-1.0, 1.0))]
        prefix = [Outcome("a", 1, 1, 0.5)]
        original = evaluate(forecasts, prefix + [Outcome("a", 5, 5, 1.0)], 1)
        changed = evaluate(forecasts, prefix + [Outcome("a", 5, 5, 999.0)], 1)
        self.assertEqual(original, changed)

    def test_duplicate_forecasts_and_outcomes_are_rejected(self):
        forecast = Forecast("a", 0, 1, 0, (0.0,))
        outcome = Outcome("a", 1, 1, 1.0)
        with self.assertRaises(ValueError):
            evaluate([forecast, forecast], [outcome], 1)
        with self.assertRaises(ValueError):
            evaluate([forecast], [outcome, outcome], 1)

    def test_date_weighting_and_cross_session_identity(self):
        forecasts = [Forecast("a", 0, 1, 0, (0.0,)), Forecast("a", 1, 1, 1, (0.0,)),
                     Forecast("b", 0, 1, 0, (0.0,))]
        outcomes = [Outcome("a", 1, 1, 0.0), Outcome("a", 2, 2, 0.0),
                    Outcome("b", 1, 1, 2.0)]
        result = evaluate(forecasts, outcomes, 2)
        self.assertEqual(result["supported_sessions"], 2)
        self.assertEqual(result["date_weighted_crps"], 1.0)  # Not pooled 2/3.

    def test_invalid_distribution_or_probability_is_rejected(self):
        for samples in [(), (float("nan"),), (float("inf"),)]:
            with self.subTest(samples=samples), self.assertRaises(ValueError):
                Forecast("a", 0, 1, 0, samples)
        with self.assertRaises(ValueError):
            brier(1.1, 0)


if __name__ == "__main__":
    unittest.main()
