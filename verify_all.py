import random
from fractions import Fraction
rng = random.Random(20050)
for _ in range(5000):
    q1 = Fraction(rng.randint(10, 50), 100); q2 = q1 + Fraction(rng.randint(1, 45), 100)
    P = Fraction(rng.randint(50, 500), 1); C = Fraction(rng.randint(10, 400), 1)
    assert (q1 * P - C > 0) == (C < q1 * P) and q2 * P - q1 * P == (q2 - q1) * P > 0
    N = Fraction(rng.randint(100, 1000), 1); m = Fraction(rng.randint(1, 30), 1); S0 = m + Fraction(rng.randint(10, 100), 1)
    assert N / (S0 - m) - N / S0 == (N * m) / ((S0 - m) * S0) > 0
    B = Fraction(rng.randint(100, 5000), 1); pG = Fraction(rng.randint(5, 50), 1); pM = pG + Fraction(rng.randint(5, 200), 1)
    assert B / pG - B / pM == (B * (pM - pG)) / (pG * pM) > 0
assert Fraction(1000, 10) - Fraction(1000, 100) == 90 and Fraction(3, 4) * 200 - 100 > 0
print("HLTH-20050 VERIFY_ALL_PASS (5000 trials)")
