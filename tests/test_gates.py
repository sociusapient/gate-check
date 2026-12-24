import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import gates


class GateTests(unittest.TestCase):
    def test_negative_arm_fires(self):
        ok, bad_failed = gates.run_negative_arm(gates.example_check, [1, 2], [1, 1])
        self.assertTrue(ok)
        self.assertTrue(bad_failed)

    def test_a_check_that_never_fails_is_caught(self):
        with self.assertRaises(gates.GateError):
            gates.run_negative_arm(lambda v: True, [1], [1], "always-true")

    def test_red_on_good_input_is_named(self):
        with self.assertRaises(gates.GateError):
            gates.run_negative_arm(lambda v: False, [1], [1], "always-false")


if __name__ == "__main__":
    unittest.main()
