# 03  -  IAM least privilege and escalation traps

**Level:** Moderate · **Time:** 45 minutes

Inspect `samples/overprivileged-policy.json` alongside `samples/requirement.json`. Unlike obvious `"Action": "*"` policies, this candidate policy hides three subtle AWS escalation traps (`NotAction`, wildcard `kms:*`, and unconditioned `iam:PassRole`).

Run `python tools/check_policy.py` to audit every statement automatically.

## Part 1: Hands-On Tasks (Submit on EZ Learn)

*The numbered questions for this lab are on its EZ Learn lab page (learn.epochzero.net/games/lab). Work from the files in this folder and type your answers there.*

## Part 2: Fix the Policy
Remove `Trap1..Trap3` cleanly so only `AllowS3Read` and `AllowCloudWatchLogs` remain, then re-run `python tools/check_policy.py` until all remaining statements print `OK (scoped)`.
