#!/usr/bin/env python3
"""A gate that has never been seen red is a candidate, not a gate.

`run_negative_arm` runs a check on the good input (must pass) and on an injected
mutant (must fail). If the mutant also passes, the check is not a gate yet.
"""
import sys


class GateError(AssertionError):
    pass


def run_negative_arm(check, good, bad, label="gate"):
    """Return (good_ok, bad_failed). Raise GateError if the alarm never fires."""
    good_ok = bool(check(good))
    bad_ok = bool(check(bad))
    if not good_ok:
        raise GateError("%s: the check is red on the good input" % label)
    if bad_ok:
        raise GateError("%s: NEGATIVE ARM FAILED — the check passed the mutant" % label)
    return good_ok, not bad_ok


def example_check(value):
    """A check worth testing: value must be a non-empty list of unique ints."""
    return isinstance(value, list) and len(value) > 0 and len(set(value)) == len(value) \
        and all(isinstance(x, int) and not isinstance(x, bool) for x in value)


def main():
    run_negative_arm(example_check, [1, 2, 3], [1, 2, 2], "unique-int-list")
    print("OK: good input passed, injected duplicate failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
