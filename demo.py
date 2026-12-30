"""Synthetic data-quality example. All times are integer ticks."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Sample:
    start: int
    end: int
    created: int


def closed_interval(sample: Sample, now: int) -> bool:
    """Only full, aligned ten-tick intervals closed by creation are usable."""
    return (
        sample.start >= 0
        and sample.start % 10 == 0
        and sample.end == sample.start + 10
        and sample.end <= sample.created <= now
    )


def assess(sample: Sample, now: int, lifetime: int = 5) -> str:
    if lifetime <= 0:
        raise ValueError("lifetime must be positive")
    if sample.created > now:
        return "future creation time"
    if not closed_interval(sample, now):
        return "invalid or unfinished interval"
    if now - sample.created >= lifetime:
        return "expired"
    return "usable for analysis"


if __name__ == "__main__":
    for label, sample in [
        ("Complete", Sample(10, 20, 21)),
        ("Fresh but open", Sample(20, 30, 24)),
        ("At deadline", Sample(10, 20, 20)),
    ]:
        print(f"{label}: {assess(sample, now=25)}")
