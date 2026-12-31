# devslm-test-demo

Created for a DevSLM end-to-end user test.

- `calculator.py` — correct utility functions; DevSLM generates unit tests for this file and runs them in its sandbox.
- `buggy.py` — deliberately buggy code (wrong discount sign, mutable default, `eval`, hard-coded fake key) so static/security scans and AI review have real findings to report.
