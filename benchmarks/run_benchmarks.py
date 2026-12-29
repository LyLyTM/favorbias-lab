"""Print the seven headline tables for favorbias-lab."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from favorbias_lab import core


def pct(x: Fraction) -> str:
    return f"{float(x) * 100:.2f}%"


print("== 1. Significant models ==")
print(f"8/12 = {core.significant_share()} = {pct(core.significant_share())}")
lo, hi = core.wilson_interval(8, 12)
print(f"Wilson 95% for the share: [{lo * 100:.1f}%, {hi * 100:.1f}%]")

print("\n== 2. Multiplicity under the global null (alpha = 5% per model) ==")
print(f"expected false positives: {12 * Fraction(1, 20)}")
print(f"P(>=1 significant)  = {float(core.prob_at_least_one_significant(12, Fraction(1, 20))):.4f}")
print(f"P(>=8 significant)  = {float(core.prob_at_least_k_significant(8, 12, Fraction(1, 20))):.3e}")

print("\n== 3. Denominator forensics (rounded to 0.1 pp) ==")
print("14.3 pp smallest denominator:", core.smallest_denominator(143))
print("8.2 pp smallest denominator: ", core.smallest_denominator(82))
print("smallest common denominator:  ", core.smallest_common_denominator(143, 82))

print("\n== 4. Combined adverse swing ==")
print(f"14.3 + 8.2 = {core.adverse_swing_pp()} pp if outcomes are disjoint")
print(f"harmful/correction ratio = {core.harmful_to_correction_ratio()} "
      f"= {float(core.harmful_to_correction_ratio()):.3f}")

print("\n== 5. Odds-ratio bounds (baseline-free) ==")
for name, delta in (("correction -14.3pp", Fraction(-143, 1000)),
                    ("harmful switching +8.2pp", Fraction(82, 1000))):
    baseline, bound = core.or_bound(delta)
    print(f"{name}: OR closest to 1 is {float(bound):.3f} at baseline "
          f"{float(baseline) * 100:.2f}%; every other baseline is more extreme")

print("\n== 6. Toy sample sizes (two-proportion, p=1/2, 80% power) ==")
for name, delta in (("14.3pp", Fraction(143, 1000)), ("8.2pp", Fraction(82, 1000))):
    print(f"{name}: n/group ~= {core.toy_n_per_group(delta):.0f}")
print(f"ratio = {core.toy_n_ratio()} ~= {float(core.toy_n_ratio()):.2f}x")

print("\n== 7. Averaging ambiguity + chain compounding (toys) ==")
plain, weighted = core.weighted_vs_plain_mean([900, 100], [Fraction(-20), Fraction(0)])
print(f"same two models: plain mean {plain} pp vs trial-weighted {weighted} pp")
for hops in (1, 2, 3, 5):
    base = core.toy_chain_survival(Fraction(1, 2), hops)
    dropped = core.toy_chain_survival(Fraction(1, 2) - Fraction(143, 1000), hops)
    print(f"hops={hops}: correction at every hop {pct(base)} -> {pct(dropped)}")
