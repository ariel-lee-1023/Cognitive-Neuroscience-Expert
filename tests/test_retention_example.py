"""Two mechanisms can have the same likelihood for every observed count."""
from fractions import Fraction
from math import comb
from unittest import TestCase


class RetentionExample(TestCase):
    def test_single_probe_does_not_identify_storage(self):
        encoded = Fraction(4, 5)
        for delay in (0, 1, 3, 10, 24):
            q = Fraction(9, 10) ** delay
            survival = encoded * q
            access = 1 - ((1 - encoded) + encoded * (1 - q))
            for count in range(11):
                def mass(p):
                    return comb(10, count) * p**count * (1-p)**(10-count)

                self.assertEqual(mass(survival), mass(access))
            if delay:
                self.assertLess(survival, encoded)
