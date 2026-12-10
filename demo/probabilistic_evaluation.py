"""Independent public scoring contracts on invented data; no market/model imports."""

from __future__ import annotations

import json
import math
from collections import defaultdict
from dataclasses import dataclass
from statistics import fmean


def brier(probability: float, outcome: int) -> float:
    if not math.isfinite(probability) or not 0 <= probability <= 1 or outcome not in (0, 1):
        raise ValueError("Expected a probability and supported binary outcome")
    return (probability - outcome) ** 2


def empirical_crps(samples: tuple[float, ...], outcome: float) -> float:
    if not samples or not math.isfinite(outcome) or any(not math.isfinite(x) for x in samples):
        raise ValueError("CRPS requires finite samples and a supported outcome")
    count = len(samples)
    absolute_error = fmean(abs(x - outcome) for x in samples)
    dispersion = sum(abs(x - y) for x in samples for y in samples) / (2 * count * count)
    return absolute_error - dispersion


@dataclass(frozen=True)
class Forecast:
    session: str
    decision: int
    horizon: int
    published_at: int
    samples: tuple[float, ...]

    def __post_init__(self) -> None:
        if (not self.session or type(self.decision) is not int or self.decision < 0
                or type(self.horizon) is not int or self.horizon <= 0
                or type(self.published_at) is not int or self.published_at > self.decision
                or self.published_at < 0):
            raise ValueError("Invalid forecast clock or late publication")
        if not isinstance(self.samples, tuple) or not 1 <= len(self.samples) <= 512:
            raise ValueError("Expected a bounded sample tuple")
        if any(not math.isfinite(x) for x in self.samples):
            raise ValueError("Unsupported forecast sample")

    @property
    def target(self) -> int:
        return self.decision + self.horizon


@dataclass(frozen=True)
class Outcome:
    session: str
    timestamp: int
    available_at: int
    value: float | None

    def __post_init__(self) -> None:
        if self.available_at < self.timestamp:
            raise ValueError("Outcome cannot be available before its event")
        if self.value is not None and not math.isfinite(self.value):
            raise ValueError("Use None for unsupported outcomes")


def evaluate(forecasts: list[Forecast], outcomes: list[Outcome], as_of: int) -> dict:
    """Exact endpoint/session alignment; unsupported labels are not zeros.

    Zero is an invented binary-event boundary for this demonstration only.
    This interface cannot prove the producer used leakage-free features.
    """
    index = {}
    for outcome in outcomes:
        key = (outcome.session, outcome.timestamp)
        if key in index:
            raise ValueError("Duplicate outcome identity")
        index[key] = outcome
    seen = set()
    by_session = defaultdict(list)
    unsupported = 0
    for forecast in forecasts:
        key = (forecast.session, forecast.decision, forecast.horizon)
        if key in seen:
            raise ValueError("Duplicate forecast identity")
        seen.add(key)
        if as_of < forecast.decision:
            raise ValueError("Evaluation precedes decision")
        outcome = index.get((forecast.session, forecast.target))
        if outcome is None or outcome.value is None or outcome.available_at > as_of:
            unsupported += 1
            continue
        probability = sum(x > 0 for x in forecast.samples) / len(forecast.samples)
        by_session[forecast.session].append({
            "crps": empirical_crps(forecast.samples, outcome.value),
            "brier": brier(probability, int(outcome.value > 0)),
        })
    means = {session: {metric: fmean(row[metric] for row in rows)
                       for metric in ("crps", "brier")}
             for session, rows in sorted(by_session.items())}
    return {
        "scope": "synthetic demonstration, not market research performance",
        "supported_forecasts": sum(len(rows) for rows in by_session.values()),
        "unsupported_forecasts": unsupported,
        "supported_sessions": len(means),
        "date_weighted_crps": fmean(v["crps"] for v in means.values()) if means else None,
        "date_weighted_brier": fmean(v["brier"] for v in means.values()) if means else None,
    }


def demonstration() -> dict:
    forecasts = [
        Forecast("invented-a", 0, 1, 0, (-1.0, 0.0, 1.0)),
        Forecast("invented-a", 1, 1, 1, (-1.0, 0.0, 1.0)),
        Forecast("invented-b", 0, 1, 0, (0.0, 1.0, 2.0)),
        Forecast("invented-b", 1, 1, 1, (0.0, 1.0, 2.0)),
    ]
    outcomes = [Outcome("invented-a", 1, 1, 0.5), Outcome("invented-a", 2, 2, -0.5),
                Outcome("invented-b", 1, 1, 1.0), Outcome("invented-b", 2, 2, None)]
    return evaluate(forecasts, outcomes, as_of=2)


if __name__ == "__main__":
    print(json.dumps(demonstration(), indent=2, sort_keys=True))
