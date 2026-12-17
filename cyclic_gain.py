"""Outward-rounded exact tests for a cyclic family of concave gain maps."""
from dataclasses import dataclass
from fractions import Fraction
from math import lcm
from typing import Iterable

@dataclass(frozen=True)
class Decision:
    feasible: bool | None
    scale: int
    returns: tuple[tuple[int, int], ...]

def _unit(x: int | Fraction) -> Fraction:
    if type(x) is not int and not isinstance(x, Fraction):
        raise TypeError("expected an integer or an exact Fraction")
    q = Fraction(x)
    if not 0 <= q <= 1:
        raise ValueError("expected a value in the closed unit interval")
    return q

def classify(rates: Iterable[int | Fraction], exponent: int, threshold: int | Fraction,
             *, ticks: int = 4096) -> Decision:
    """Certify feasibility, infeasibility, or leave it undecided.

    Test x[i] = rates[i]*(1-(1-x[(i+1)%m])**exponent) on [threshold,1].
    The output contains outward integer bounds, in units of 1/scale, for
    the return at threshold after one complete circuit starting at each row.
    Increase ticks to refine inconclusive certificates (exact equality
    may remain inconclusive).
    """
    if type(exponent) is not int or exponent < 1:
        raise ValueError("exponent must be a positive integer")
    if type(ticks) is not int or ticks < 1:
        raise ValueError("ticks must be a positive integer")
    a = _unit(threshold)
    bs = tuple(_unit(b) for b in rates)
    if not bs:
        raise ValueError("at least one rate is required")
    scale = lcm(ticks, a.denominator)
    at = a.numerator*(scale//a.denominator)
    base = scale**exponent
    limits = []
    for start in range(len(bs)):
        lo = hi = at
        # The first factor of the written composition is applied last.
        for off in range(len(bs)-1,-1,-1):
            q = bs[(start+off)%len(bs)]
            den = q.denominator*base
            mul = q.numerator*scale
            lo = mul*(base-(scale-lo)**exponent)//den
            hi = (mul*(base-(scale-hi)**exponent)+den-1)//den
        limits.append((lo, hi))
    verdict = (False if any(hi < at for _,hi in limits) else
               True if all(at <= lo for lo,_ in limits) else None)
    return Decision(verdict, scale, tuple(limits))
