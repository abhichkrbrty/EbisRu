"""Original educational pipeline. Every input value is entirely synthetic."""
from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import math
from typing import Any


def timestamp(value: str) -> int:
    """Require an explicit UTC offset; toy data use whole UTC seconds."""
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None or dt.utcoffset() is None or dt.microsecond:
        raise ValueError('An aware whole-second timestamp is required')
    return int(dt.astimezone(timezone.utc).timestamp())


def utc(value: int) -> str:
    return datetime.fromtimestamp(value, timezone.utc).isoformat().replace('+00:00', 'Z')


@dataclass(frozen=True)
class Session:
    name: str
    start: int
    end: int


@dataclass(frozen=True)
class Event:
    source_id: str
    time: int
    kind: str
    symbol: str
    bid: float | None = None
    ask: float | None = None
    price: float | None = None
    size: float | None = None

    @property
    def quote_valid(self) -> bool:
        return (self.kind == 'quote' and self.bid is not None
                and self.ask is not None and 0 < self.bid <= self.ask)


def number(value: Any) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError('A finite numeric value is required')
    result = float(value)
    if not math.isfinite(result):
        raise ValueError('A finite numeric value is required')
    return result


def normalize(raw: dict[str, Any]) -> Event:
    """Two invented input schemas, with no provider-specific payloads."""
    if not isinstance(raw.get('id'), str) or not raw['id']:
        raise ValueError('A source identity is required')
    if raw.get('symbol') != 'SYNTH':
        raise ValueError('Only the invented SYNTH instrument is supported')
    base = dict(source_id=raw['id'], time=timestamp(raw['at']), symbol='SYNTH')
    if raw.get('type') == 'q':
        return Event(**base, kind='quote', bid=number(raw['b']), ask=number(raw['a']))
    if raw.get('type') == 't':
        price, size = number(raw['p']), number(raw['n'])
        if price <= 0 or size <= 0:
            raise ValueError('Trade price and size must be positive')
        return Event(**base, kind='trade', price=price, size=size)
    raise ValueError('Unknown event schema')


def pipeline(raw_events: list[dict[str, Any]], sessions: list[Session],
             decisions: list[int], max_quote_age: int = 2) -> dict[str, Any]:
    """Small in-memory illustration; session bounds are [start, end)."""
    if max_quote_age < 0:
        raise ValueError('Quote age limit must be nonnegative')
    ordered_sessions = sorted(sessions, key=lambda s: s.start)
    if len({s.name for s in sessions}) != len(sessions):
        raise ValueError('Session names must be unique')
    for i, session in enumerate(ordered_sessions):
        if session.start >= session.end:
            raise ValueError('Empty session')
        if i and session.start < ordered_sessions[i - 1].end:
            raise ValueError('Overlapping sessions')

    def session_for(t: int) -> Session:
        matches = [s for s in ordered_sessions if s.start <= t < s.end]
        if len(matches) != 1:
            raise ValueError('Timestamp outside declared sessions')
        return matches[0]

    unique: dict[str, Event] = {}
    duplicates = 0
    for raw in raw_events:
        event = normalize(raw)
        session_for(event.time)
        if event.source_id in unique:
            if unique[event.source_id] != event:
                raise ValueError('Conflicting duplicate source identity')
            duplicates += 1
        unique[event.source_id] = event
    if len(set(decisions)) != len(decisions):
        raise ValueError('Duplicate decision timestamp')
    for t in decisions:
        session_for(t)

    partitions = {s.name: [] for s in ordered_sessions}
    for event in sorted(unique.values(), key=lambda e: (e.time, e.source_id)):
        partitions[session_for(event.time).name].append(event)
    rows = []
    for session in ordered_sessions:
        quotes = [e for e in partitions[session.name] if e.kind == 'quote']
        quote_times = [e.time for e in quotes]
        previous_mid = None
        for t in sorted(d for d in decisions if session.start <= d < session.end):
            # Ties in this toy source use lexical source-ID order, never input order.
            idx = bisect_right(quote_times, t) - 1
            quote = quotes[idx] if idx >= 0 else None
            reason = ('no_quote' if quote is None else
                      'invalid_latest_quote' if not quote.quote_valid else
                      'stale_quote' if t - quote.time > max_quote_age else 'supported')
            mid = (quote.bid + quote.ask) / 2 if reason == 'supported' else None
            change = (10000 * math.log(mid / previous_mid)
                      if mid is not None and previous_mid is not None else None)
            rows.append(dict(session=session.name, at=utc(t),
                             quote_at=utc(quote.time) if quote else None,
                             supported=reason == 'supported', reason=reason,
                             midpoint=mid,
                             spread=round(quote.ask - quote.bid, 8) if mid is not None else None,
                             past_log_return_bp=round(change, 6) if change is not None else None))
            # A missing observation breaks this simple feature's supported history.
            previous_mid = mid
    return dict(synthetic=True, quality=dict(input_events=len(raw_events),
                unique_events=len(unique), identical_duplicates=duplicates,
                invalid_quotes=sum(e.kind == 'quote' and not e.quote_valid for e in unique.values()),
                trades=sum(e.kind == 'trade' for e in unique.values())), rows=rows)


def example() -> tuple[list[dict[str, Any]], list[Session], list[int]]:
    """Literal invented toy values; not generated from market observations."""
    sessions = [Session('toy-session-A', timestamp('2030-01-07T14:30:00Z'),
                        timestamp('2030-01-07T14:30:10Z')),
                Session('toy-session-B', timestamp('2030-01-08T14:30:00Z'),
                        timestamp('2030-01-08T14:30:10Z'))]
    events = [
        dict(id='q1', type='q', symbol='SYNTH', at='2030-01-07T14:30:00Z', b=99, a=101),
        dict(id='t1', type='t', symbol='SYNTH', at='2030-01-07T14:30:01Z', p=100, n=3),
        dict(id='q2', type='q', symbol='SYNTH', at='2030-01-07T14:30:02Z', b=100, a=102),
        dict(id='q3', type='q', symbol='SYNTH', at='2030-01-07T14:30:03Z', b=103, a=102),
        dict(id='q4', type='q', symbol='SYNTH', at='2030-01-07T14:30:05Z', b=101, a=103),
        dict(id='q5', type='q', symbol='SYNTH', at='2030-01-08T14:30:01Z', b=199, a=201),
    ]
    events.append(dict(events[0]))
    decisions = [sessions[0].start + k for k in [0, 1, 2, 3, 5, 8]]
    decisions += [sessions[1].start, sessions[1].start + 1]
    return events, sessions, decisions


if __name__ == '__main__':
    print(json.dumps(pipeline(*example()), indent=2, sort_keys=True, allow_nan=False))
