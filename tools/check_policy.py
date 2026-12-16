#!/usr/bin/env python3
"""Student helper: inspect IAM policy statements against least-privilege rules."""
import json
from pathlib import Path

policy = json.loads((Path(__file__).parents[1] / "samples" / "overprivileged-policy.json").read_text(encoding="utf-8"))
for idx, st in enumerate(policy["Statement"], 1):
    sid = st.get("Sid", f"stmt-{idx}")
    flags = []
    if "NotAction" in st:
        flags.append("CRITICAL: NotAction grants every AWS action EXCEPT listed item")
    act = st.get("Action", [])
    acts = [act] if isinstance(act, str) else act
    if any("*" in a for a in acts):
        flags.append(f"HIGH: wildcard Action {acts}")
    if st.get("Resource") == "*":
        flags.append("HIGH: Resource '*'")
    if "iam:PassRole" in acts and "Condition" not in st:
        flags.append("HIGH: iam:PassRole without Condition (iam:PassedToService)")
    print(f"[{sid}] -> {', '.join(flags) if flags else 'OK (scoped)'}")
