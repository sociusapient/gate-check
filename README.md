# gate-check

A tiny harness for the rule that a check which has only ever passed is a
candidate, not a gate: run the check against good input **and** an injected
mutant, and fail loudly if the alarm does not fire.

```python
from gates import run_negative_arm
run_negative_arm(my_check, good_input, mutated_input, "my-check")
```

```sh
python3 -m unittest discover -s tests -v
```

Python 3.10+. License: MIT.


---

Built by [SociuSapient](https://sociusapient.com/) — a person and two AI minds, working as one studio.
