"""Exact-arithmetic checks of the reciprocity (favor-bias) abstract.

Source read: abstract of arXiv:2612.43661, "From Favor to Influence:
Reciprocity in LLM Decision-Making" (Angana Borah, Edward Ajayi, Rada
Mihalcea; submitted 27 Dec 2026). This lab does not reimplement the study;
it formalises what the published numbers imply, bound, or leave open.

Published numbers used:
- 8 of 12 models show significant benefactor bias.
- In multi-agent settings, advice from a benefited agent reduces correction
  by 14.3 percentage points and increases harmful switching by 8.2 pp,
  on average among initially neutral agents.
- Downstream impacts measured in safety, healthcare and hiring settings
  (no numbers in the abstract).

The abstract does not state: model names, per-model effect sizes, trial
counts / denominators, baselines for correction or harmful switching,
whether the pp averages are weighted by trials or plain means over models,
significance thresholds, or any downstream effect size.
"""
from fractions import Fraction
from math import comb, sqrt

MODELS = 12
SIGNIFICANT = 8
CORRECTION_DROP_PP = Fraction(143, 10)   # 14.3 pp
HARMFUL_RISE_PP = Fraction(82, 10)       # 8.2 pp
CONTEXTS = ("safety", "healthcare", "hiring")


def significant_share() -> Fraction:
    return Fraction(SIGNIFICANT, MODELS)


def wilson_interval(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    ph = k / n
    denom = 1 + z * z / n
    centre = (ph + z * z / (2 * n)) / denom
    half = z * sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / denom
    return centre - half, centre + half


def prob_at_least_k_significant(k: int, n: int, alpha: Fraction) -> Fraction:
    """Exact P(>=k of n tests significant) if every null is true."""
    return sum(
        Fraction(comb(n, i)) * alpha ** i * (1 - alpha) ** (n - i)
        for i in range(k, n + 1)
    )


def prob_at_least_one_significant(n: int, alpha: Fraction) -> Fraction:
    return 1 - (1 - alpha) ** n


def _rounds_to_tenths(k: int, n: int, tenths_of_percent: int) -> bool:
    return int(Fraction(k * 1000, n) + Fraction(1, 2)) == tenths_of_percent


def smallest_denominator(tenths_of_percent: int, limit: int = 100000) -> tuple[int, list[int]]:
    for n in range(1, limit + 1):
        ks = [k for k in range(n + 1) if _rounds_to_tenths(k, n, tenths_of_percent)]
        if ks:
            return n, ks
    raise ValueError("no denominator within limit")


def smallest_common_denominator(a: int, b: int, limit: int = 100000) -> tuple[int, list[int], list[int]]:
    for n in range(1, limit + 1):
        ka = [k for k in range(n + 1) if _rounds_to_tenths(k, n, a)]
        if not ka:
            continue
        kb = [k for k in range(n + 1) if _rounds_to_tenths(k, n, b)]
        if kb:
            return n, ka, kb
    raise ValueError("no common denominator within limit")


def adverse_swing_pp() -> Fraction:
    """Correction lost plus harmful switching gained, if disjoint outcomes."""
    return CORRECTION_DROP_PP + HARMFUL_RISE_PP


def harmful_to_correction_ratio() -> Fraction:
    return HARMFUL_RISE_PP / CORRECTION_DROP_PP


def odds_ratio(baseline: Fraction, delta: Fraction) -> Fraction:
    """OR of an outcome moving from baseline to baseline+delta (fractions)."""
    after = baseline + delta
    if not (0 < baseline < 1 and 0 < after < 1):
        raise ValueError("baseline and shifted rate must lie in (0, 1)")
    return (after / (1 - after)) / (baseline / (1 - baseline))


def or_bound(delta: Fraction) -> tuple[Fraction, Fraction]:
    """Baseline closest to 1/2 gives the OR closest to 1 for a pp shift.

    Returns (baseline_at_bound, or_at_bound): for a drop this is the maximum
    OR (least extreme), for a rise the minimum OR (least extreme). Any other
    baseline makes the same pp shift a more extreme odds ratio.
    """
    baseline = (1 - delta) / 2
    return baseline, odds_ratio(baseline, delta)


def baseline_range(delta_pp: Fraction) -> tuple[Fraction, Fraction]:
    """Feasible baseline interval (percent) for a pp shift."""
    lo = max(Fraction(0), -delta_pp)
    hi = min(Fraction(100), 100 - delta_pp)
    return lo, hi


def relative_change(baseline_percent: Fraction, delta_pp: Fraction) -> Fraction:
    return delta_pp / baseline_percent


def toy_n_per_group(delta: Fraction, z_alpha: float = 1.959964, z_power: float = 0.841621) -> float:
    """Two-proportion n/group at worst-case p=1/2, 80% power (toy)."""
    return (z_alpha + z_power) ** 2 * 2 * 0.25 / float(delta) ** 2


def toy_n_ratio() -> Fraction:
    """Ratio of toy sample sizes for the two effects: (14.3/8.2)^2."""
    return (CORRECTION_DROP_PP / HARMFUL_RISE_PP) ** 2


def weighted_vs_plain_mean(weights: list[int], effects_pp: list[Fraction]) -> tuple[Fraction, Fraction]:
    """(plain mean, trial-weighted mean) -- the abstract says only 'on average'."""
    plain = sum(effects_pp) / len(effects_pp)
    weighted = sum(w * e for w, e in zip(weights, effects_pp)) / sum(weights)
    return plain, weighted


def toy_chain_survival(per_hop_correction: Fraction, hops: int) -> Fraction:
    """Toy: probability an error is corrected at every hop of an advice chain."""
    return per_hop_correction ** hops
