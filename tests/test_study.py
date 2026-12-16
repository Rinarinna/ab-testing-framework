import unittest
from study import study as s


class StudyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = s.run()

    def test_null(self):
        self.assertEqual(s.compare(0, 20, 0, 20)['p_value'], 1)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            s.compare(51, 50, 25, 50)

    def test_srm_gate(self):
        self.assertEqual(self.rows[2]['decision'], 'check allocation')
        self.assertLess(self.rows[2]['p_value'], .05)

    def test_power_scaling(self):
        self.assertAlmostEqual(s.mde(.15, 400), s.mde(.15, 100)/2)

    def test_bootstrap(self):
        self.assertGreater(self.rows[1]['ci_low'], 0)
