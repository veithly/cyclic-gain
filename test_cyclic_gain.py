import random
import unittest
from fractions import Fraction as F
from cyclic_gain import classify

class CycleChecks(unittest.TestCase):
    def test_constant(self):
        self.assertIs(classify([F(4,5)]*3,3,F(1,3)).feasible,True)
        self.assertIs(classify([F(1,5)]*3,3,F(1,3)).feasible,False)

    def test_boundary(self):
        self.assertIs(classify([0],3,0).feasible,True)
        self.assertIs(classify([1,1,1],4,1).feasible,True)
        self.assertIs(classify([1,1,0],4,1).feasible,False)
        self.assertIs(classify([F(1,2)],2,F(1,2),ticks=1).feasible,None)

    def test_validation(self):
        for b in ([],[0.5],[2],[-1]):
            with self.assertRaises((TypeError,ValueError)):
                classify(b,2,0)
        for e in (0,True,2.5):
            with self.assertRaises(ValueError):
                classify([1],e,0)
        with self.assertRaises(ValueError):
            classify([1],2,0,ticks=0)

    def test_direct_fraction(self):
        rng = random.Random(1834)
        for _ in range(400):
            m = rng.randint(1,5)
            k = rng.randint(1,3)
            a = F(rng.randrange(11),10)
            b = [F(rng.randrange(11),10) for _ in range(m)]
            d = classify(b,k,a,ticks=rng.randint(1,10_000))
            y = []
            for j in range(m):
                v = a
                for w in (b[j:]+b[:j])[::-1]:
                    v = w*(1-(1-v)**k)
                y.append(v)
            for v,(lo,hi) in zip(y,d.returns,strict=True):
                self.assertLessEqual(F(lo,d.scale),v)
                self.assertLessEqual(v,F(hi,d.scale))
            if d.feasible is not None:
                self.assertEqual(d.feasible,all(a<=v for v in y))
