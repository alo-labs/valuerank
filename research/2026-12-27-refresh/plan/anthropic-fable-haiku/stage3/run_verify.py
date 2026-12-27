#!/usr/bin/env python3
"""Stage 3 verification: run the skill's verify_claim_support + validate_report
(sys.path primed with the skill scripts dir; the -I interpreter does not add it).
Run: python3 -I run_verify.py  (inside stage3/)
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SK = "/Users/shafqat/projects/silver-bullet/sb-optimax/skills/silver-deep-research/scripts"
sys.path.insert(0, SK)
sys.argv = ["verify_claim_support.py", "verify", "--dir", str(HERE)]
import verify_claim_support as v

v.main()
