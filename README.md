# Cyclic Gain

Certify whether a circular family of monotone saturating gain maps has a fixed
point with every coordinate at least a chosen threshold. Input rates and
thresholds are exact rational numbers in the closed unit interval.

    >>> from fractions import Fraction as Q
    >>> from cyclic_gain import classify
    >>> classify([Q(4,5)]*3, 3, Q(1,3)).feasible
    True
    >>> classify([Q(1,5)]*3, 3, Q(1,3)).feasible
    False

The equation is `x[i] = rates[i]*(1-(1-x[(i+1)%m])**exponent)`. Feasibility is
equivalent to every one-cycle return map carrying the threshold to at least
itself. To see sufficiency, each monotone return map has a greatest fixed
point above any postfixed value. Moving the first factor of one return to the
end and applying the rolling rule for greatest fixed points makes those
greatest values form a cyclic fixed point. For necessity, scale a feasible
point down coordinatewise by the same factor until the chosen coordinate
equals the threshold. The gain maps are star-shaped toward zero, so their
composition sends the rescaled starting value at least as far as itself.

All computations use integer bounds with outward rounding at every step,
requiring quadratic many map evaluations in the cycle length. Raising
`ticks` can settle some inconclusive results. `None` never certifies either
answer, and exact boundary cases may remain inconclusive. Big-integer work
grows with the exponent and grid precision.

Python 3.10+, standard library only. Run `python -B -m unittest` and
`python -B -m doctest README.md`. MIT licensed.
