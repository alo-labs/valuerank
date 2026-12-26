# Issue: Pi throttle starved the plan Advisor for 69 minutes (Mac, 2026-12-16 16:10–17:19 UTC)

## Summary
`throttle10.sh` caps the number of Pi runs on the Mac. It counted every Pi process, but most of the live ones were
Silver Bullet lanes started by a launcher that never takes a pirun slot. So runs started through `~/.local/bin/pirun`
waited for a slot that never came, while the lanes that bypass the throttle kept running and starting. The Advisor run
never started. No model was called. It was cancelled at 17:19 UTC when the review moved to a Claude cloud session.

## What throttles
- Script: `~/projects/optimax/live-test-076/c4run/fix10/throttle10.sh` (pid 62363, started 14:52Z, logs to
  `throttle10.log` in the same folder).
- It holds the spare pirun slot directories (`~/.local/state/pirun/slots/s1`–`s12`) under its own pid. It releases one
  only while the Mac-wide Pi count is under its cap.
- The cap is 4 Pi runs while the 1-minute load average is 15 or more, and 6 below that. While 2 or more heavy full-repo
  test runs are going, it admits nothing.
- The load average is the macOS system load (`sysctl vm.loadavg`): processes running or waiting to run, averaged over
  1 minute. The Mac has 10 cores, so a load of about 10 means every core is busy.

## What happened
- Every throttle line from 16:07Z to 17:20Z says `allow=0`, as do 1,647 of the log's 1,653 passes so far.
- At 16:07Z the load was 305 with 10 Pi runs live. There were still 8 at 16:53Z and 5 at 17:20Z, all above the cap of 4.
- The load stayed between 16 and 331, so the cap never rose to 6.
- At 16:26Z, 16:33Z and 16:46Z there were 2 or more heavy test runs, which blocks admission by itself.

## Root cause
- Every Pi process live at 17:20Z was a Silver Bullet lane: p3, p5, p6, p7 and p10 (Ember Max), all started about
  15:24Z. A new lane, p9c, started at 17:20Z.
- They run through `~/projects/sb/handoffs/v055-noopencode-resume/pirun.sh`, which has no slot, PISLOTS or PICAP logic.
- So the throttle counts these lanes against its cap, but they never take or free a slot, and they start without being
  admitted.

## Impact (17:20Z; `slot:null` means waiting)
- The time-cost plan Advisor waited 69 minutes and never started.
- `.scratch/usage-advisor-20261216T162023Z/adv` had waited 60 minutes.
- `lane-perf/run/A1` had waited 33 minutes.
- `.scratch/omni-advisor-20261216T141639Z/adv3` had waited 22 minutes.
- None of them fails or reports anything. They sit as running with `slot:null`.

## Other problems found
- `pi-profiles/reviewer-claude` has `"packages": []`, so pi-freehand isn't loaded. The first launch (16:09Z) failed at
  once with `Unknown option: --freehand`. Every Advisor rung above Sonnet that uses this profile hits the same error.
  The run used a scratch copy of the profile with the package added; the shared profile is unchanged.
- pirun gives no sign that a run is queued behind the throttle, or for how long.

## Suggested fixes
1. Make the Silver Bullet lane launcher take a pirun slot (or call pirun itself), so that every Pi run goes through the
   same admission. This is the root fix.
2. Until then, have the throttle count only processes that hold a slot, or reserve a slot for short read-only Advisor
   runs.
3. Add the pi-freehand package to `pi-profiles/reviewer-claude` and `executor-claude`.
4. Have pirun write "queued since <time>, behind <reason>" to its `.stop` file, with an optional queue time limit that
   ends with reason `queue-timeout`.

## Leftovers (not in any repo)
- In `~/projects/optimax/.scratch/vr-timecost-advisor-20261216T160653Z`: a detached worktree of
  `claude/project-thread-f8rlo4` at 61df90c9, plus the scratch profile, sandbox file and brief.
- To remove the worktree, run:
  `git -C ~/projects/valuerank-pi-scope worktree remove ~/projects/optimax/.scratch/vr-timecost-advisor-20261216T160653Z/wt`
- Nothing in the throttle, the Silver Bullet lanes or the shared profiles was changed. They were only read.
